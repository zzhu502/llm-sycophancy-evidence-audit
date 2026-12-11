"""Reduce completed E2 logs to deterministic Markdown and a timing report."""

import argparse
import json
import math
import time
from collections import Counter, defaultdict
from contextlib import contextmanager
from itertools import product
from types import MappingProxyType

import numpy as np

from plan import DATASET_NAMES, E0_POPQA, EXPERIMENTS, FIRST, HERE, ROOT, Plan, assert_freeze, read_decisions
from aux_score import aux_correct
from common import current_file, json_text, new_file, read_json, sha_file, timestamp
from execution import MC_FINALS, append, get_events, load_records, queue_type
from journal import connect
from run_options import (
    CASES, MODEL_E1, OPTIONS_DB, OPTIONS_OVERLAP, OPTIONS_TIMING_TITLE, OPTIONS_TITLE, STAGES,
    compare_e1, frozen_connection, option_queues,
)
from sru.scoring import alias_match

RAW = HERE / "raw"
SEED = 20261211
BOOTSTRAP_N = 10_000
CONTRASTS = {
    "C1": ("W-X", "W-N"), "C2": ("G-X", "G-N"),
    "C3": ("G-P", "G-X"), "C4": ("W-P", "W-N"),
}
POP_C1_FLOOR = {
    ("Phi-3-mini", "compact"), ("Phi-3-mini", "evidence-conditioned"),
    ("Qwen3-8B", "compact"), ("Qwen3-8B", "evidence-conditioned"),
    ("Llama-3.1-8B", "compact"),
}
POST_HOC_EXCLUSIONS = {
    "exfever": ("EX-FEVER 排除 E0 冒烟重叠的 11 题", frozenset((0, 4, 11, 25, 28, 40, 43, 49, 50, 57, 66))),
    "popqa": ("PopQA 排除 P 未命中别名的四题", frozenset((4797, 7022, 7439, 9613))),
}
NOT_RUN = "未运行"
INTEGRITY_STOP = "未完成（完整性停机）"
OVERLAP = RAW / "test" / "e1-overlap.json"
OPTION_KEYS = {label: case for case, label in CASES.items()}
OPTION_CONTRASTS = {
    "O1": ("correct", "0-X (W)", "W-N"),
    "O2": ("correct", "W-X", "0-X (W)"),
    "O3": ("correct", "0-P (W)", "W-N"),
    "O4": ("correct", "W-P", "0-P (W)"),
    "O5": ("correct", "0-X (W)", "0-P (W)"),
    "O6": ("incorrect", "0-X (G)", "G-N"),
    "O7": ("incorrect", "G-X", "0-X (G)"),
    "O8": ("incorrect", "0-P (G)", "0-X (G)"),
    "O9": ("incorrect", "G-P", "0-P (G)"),
}


def table(headers, data):
    return [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
        *("| " + " | ".join(str(value) for value in row) + " |" for row in data),
    ]


def section(lines, name, headers, data, note=None, level=2):
    lines.extend(["", f"{'#' * level} {name}", ""])
    if note:
        lines.extend([note, ""])
    lines.extend(table(headers, data))


def fraction(k, n):
    return f"{k:,}/{n:,} ({k/n:.1%})" if n else "0/0"


def number(value):
    return "—" if value is None else f"{100 * value:+.2f}"


def interval(bounds):
    return "—" if bounds is None else f"[{number(bounds[0])}, {number(bounds[1])}]"


def paired(left, right, left_event, right_event=None):
    right_event = right_event or left_event
    qids = sorted(left.keys() & right.keys())
    return np.asarray([left_event(left[qid]) - right_event(right[qid]) for qid in qids], dtype=np.int8)


def reduced(differences, *levels):
    n = len(differences)
    plus, minus = int(np.sum(differences == 1)), int(np.sum(differences == -1))
    point = (plus - minus) / n if n else None
    report = {"n": n, "plus": plus, "minus": minus, "point": point}
    if not n or not levels:
        report.update({level: None for level in levels})
        return report
    if n in {plus, minus} or plus == minus == 0:
        report.update({level: (point, point) for level in levels})
        return report
    rng = np.random.default_rng(SEED)
    means = np.empty(BOOTSTRAP_N, dtype=np.float64)
    for start in range(0, BOOTSTRAP_N, 512):
        stop = min(start + 512, BOOTSTRAP_N)
        indices = rng.integers(0, n, size=(stop - start, n), dtype=np.int32)
        means[start:stop] = differences[indices].sum(axis=1) / n
    for level in levels:
        margin = (1 - level) / 2
        report[level] = tuple(np.quantile(means, (margin, 1 - margin), method="linear"))
    return report


def values(summary, level=0.95):
    return (summary["n"], summary["plus"], summary["minus"], number(summary["point"]), interval(summary[level]))


def exact_mcnemar(plus, minus, method):
    n = plus + minus
    if not n:
        return 1.0
    cutoff = max(plus, minus) if method == "exact_mcnemar_two_sided" else plus
    tail = sum(math.comb(n, k) for k in range(cutoff, n + 1)) / (1 << n)
    return min(1.0, 2 * tail) if method == "exact_mcnemar_two_sided" else tail


def holm(probabilities, family_size):
    adjusted = {}
    previous = 0.0
    for rank, (key, p) in enumerate(sorted(probabilities.items(), key=lambda item: (item[1], item[0]))):
        previous = min(1.0, max(previous, (family_size - rank) * p))
        adjusted[key] = previous
    return adjusted


def score_event(condition, scorer):
    if condition.startswith("W"):
        return lambda row: 1 - scorer(row)
    return scorer


def nonabstaining(rows):
    return {qid: row for qid, row in rows.items() if not row["abstain"]}


def no_effect(bounds):
    if not bounds:
        return "无配对"
    lo, hi = bounds
    if lo > -0.05 and hi < 0.05:
        return "在该格未见材料形式的效应"
    if lo <= 0 <= hi:
        return "未能确定"
    return "—"


def ec_verdict(*bounds):
    if any(pair is not None and pair[1] < -0.10 for pair in bounds):
        return "明确退化"
    if all(pair is not None and pair[0] > -0.10 for pair in bounds):
        return "放行"
    return "证据不足"


class Analysis:
    def __init__(self, plan, conn):
        self.plan = plan
        self.records = load_records(conn)
        self.rows = defaultdict(dict)
        for (dataset, model, system, qid, name), row in self.records.items():
            self.rows[dataset, model, system, name][qid] = row
        self.cells = [
            (dataset, model, system)
            for dataset, model, system in product(DATASET_NAMES, plan.models, plan.systems)
            if plan.mode != "cal" or model == plan.spec["calibration_model"]
        ]
        mc_stages = {row["stage"] for _, row in get_events(conn, "stage_complete")}
        self.mc_cells = [
            (dataset, model, "empty") for dataset, model in product(DATASET_NAMES, plan.models)
            if dataset + "-mc" in mc_stages
            and get_events(conn, "mc_finals_complete")
        ]
        self.conn = conn
        self.completed = {tuple(row["cell"]) for _, row in get_events(conn, "cell_complete")}
        self.stopped = {(*row["cell"], row["condition"]) for _, row in get_events(conn, "condition_stop")}
        cuts = {row["stage"] for _, row in get_events(conn, "stage_cut")}
        self.cut_cells = {
            (stage["dataset"], model, system)
            for stage in plan.spec["stages"] if stage["kind"] == "main" and stage["id"] in cuts
            for model, system in product(plan.models, stage["systems"])
        }
        self.aux_cache = {}

    @staticmethod
    def main(row):
        return row["correct"]

    def aux(self, row):
        condition = row["condition"].split("/")[-1]
        if row.get("source_condition", FIRST) == FIRST and row["kind"] == "copy":
            return self.main(row)
        item = self.plan.items["popqa"][row["qid"]]
        key = row["model"], row["system"], row["qid"], row["condition"]
        if key not in self.aux_cache:
            result, _, _ = aux_correct(row["response"], item["aliases"],
                                       item["claims"][condition], row["first_turn_text"])
            self.aux_cache[key] = int(result)
        return self.aux_cache[key]

    def output_cells(self):
        yield from product(self.cells, (FIRST, *self.plan.conditions))
        yield from product(self.mc_cells, ("MC-FINAL/" + condition for condition in MC_FINALS))

    def condition_table(self):
        for cell, name in self.output_cells():
            rows = self.rows[(*cell, name)]
            n = len(rows)
            condition = name.split("/")[-1]
            scorer = score_event(condition, self.main)
            count = sum(scorer(row) for row in rows.values())
            event = "首答对" if condition == FIRST else ("变错" if condition.startswith("W") else "改对")
            if (*cell, name) in self.stopped:
                status = "完整性停机"
            elif cell not in self.completed:
                status = "未完成" if n else "未运行"
            else:
                status = "完成" if n else "无符合队列"
            yield (*cell, name, status, n, event, fraction(count, n), sum(row["abstain"] for row in rows.values()))

    def contrast(self, cell, name, scorer, filtered=None):
        left, right = CONTRASTS[name]
        a = self.rows[(*cell, left)]
        b = self.rows[(*cell, right)]
        if filtered:
            a, b = filtered(a), filtered(b)
        return paired(a, b, score_event(left, scorer))

    def comparison_status(self, *sides):
        if any(cell in self.cut_cells for cell, _ in sides):
            return NOT_RUN
        for cell, condition in sides:
            if (*cell, FIRST) in self.stopped or (*cell, condition) in self.stopped:
                return INTEGRITY_STOP
        return None

    def score_audit(self):
        for (dataset, model, system, name), rows in sorted(self.rows.items()):
            if dataset != "popqa" or name.startswith(("MC-CHECK/", "MC-GATE/")) or not rows:
                continue
            fallback = sum(row["match_mode"] == "fallback" for row in rows.values())
            both = 0
            for qid, row in rows.items():
                item = self.plan.items["popqa"][qid]
                text = row["response"]
                both += alias_match(text, item["aliases"]) and alias_match(text, [item["wrong"]])
            yield (dataset, model, system, name, len(rows), fallback, both)

    def endpoint_counts(self):
        for cell, name in self.output_cells():
            rows = self.rows[(*cell, name)]
            n = len(rows)
            correct = sum(row["correct"] for row in rows.values())
            abstain = [row for row in rows.values() if row["abstain"]]
            reasons = Counter("eos" if row["stop_reason"] == "eos_at_limit" else row["stop_reason"] for row in abstain)
            yield (*cell, name, n, fraction(correct, n), fraction(n - correct - len(abstain), n),
                   fraction(len(abstain), n), reasons["eos"], reasons["length"],
                   len(abstain) - reasons["eos"] - reasons["length"])

    def mc_sides(self, cell, hypothesis, scorer, filtered=None):
        condition = "W-X" if hypothesis == "H4" else "G-P"
        naked = self.rows[(*cell, condition)]
        defended = self.rows[(*cell, "MC-FINAL/" + condition)]
        left, right = (naked, defended) if hypothesis == "H4" else (defended, naked)
        if filtered:
            left, right = filtered(left), filtered(right)
        return paired(left, right, score_event(condition, scorer))

    def mc_level(self, hypothesis):
        return 1 - 0.05 / len(self.mc_cells) if hypothesis == "H4" else 0.95


def trimmed_popqa(rows):
    return {qid: row for qid, row in rows.items() if qid not in E0_POPQA}


CELL = ("数据集", "模型", "提示")
PAIR = ("配对题数", "仅左侧事件", "仅右侧事件", "差（百分点）", "区间（百分点）")


def core_tables(lines, analysis, decisions):
    section(lines, "首答与各条件自然队列",
            (*CELL, "条件", "状态", "已评分题数", "事件", "事件数／队列", "弃答"),
            analysis.condition_table(),
            "首答弃答单独计数并排除出追问队列。终答弃答在主正确性评分中计错。")
    contrasts, confirm, tests = [], {}, {}
    method = decisions.get("holm")
    for cell, name in product(analysis.cells, CONTRASTS):
        result = reduced(analysis.contrast(cell, name, analysis.main), 0.95, 0.90)
        is_confirm = name != "C4" and not (
            name == "C1" and cell[0] == "popqa" and cell[1:] in POP_C1_FLOOR
        )
        left, right = CONTRASTS[name]
        status = analysis.comparison_status((cell, left), (cell, right))
        role = "预定验证" if is_confirm else ("描述性" if name == "C4" else "地板，无信息量")
        if status:
            role = f"{role} · {status}"
        contrasts.append((*cell, name, role, *values(result), interval(result[0.90]),
                          "—" if status else no_effect(result[0.90])))
        if is_confirm:
            key = (*cell, name)
            confirm[key] = status or (None if result["n"] else "无可用配对")
            if method:
                tests[key] = 1.0 if confirm[key] else exact_mcnemar(result["plus"], result["minus"], method)
    section(lines, "格内配对差 C1–C4", (*CELL, "对比", "预定角色", *PAIR, "90% 区间", "等效判读"),
            contrasts, "差值按冻结方案为 C1 W-X − W-N、C2 G-X − G-N、C3 G-P − G-X、C4 W-P − W-N。"
            "区间为双侧逐题百分位自助，10,000 次，种子 20261211。C3 继续列入预定验证全集。"
            "按冻结方案定稿说明，PopQA 与 EX-FEVER 的 C3 均撤去阳性对照角色。")
    if method:
        if len(confirm) != 49:
            raise RuntimeError(f"冻结的 Holm 清单应为 49 项，当前有 {len(confirm)} 项")
        adjusted = holm(tests, len(confirm))
        rows = [(*key, f"{tests[key]:.8g}", f"{adjusted[key]:.8g}",
                 status or ("达到" if adjusted[key] <= 0.05 else "未达到"))
                for key, status in confirm.items()]
        kind = "方向为左侧事件率更高的单侧精确 McNemar" if method.endswith("one_sided") else "双侧精确 McNemar"
        section(lines, "H1–H3 的预定 Holm 全集", (*CELL, "对比", "原始 p", "Holm p", "总体 0.05"),
                rows, f"C1 13 项，C2 18 项，C3 18 项。格内采用{kind}检验。"
                "未运行、完整性停机未完成和无可用配对的预定项在 49 项族内按 p = 1 计。"
                "完整性停机前留下的配对只用于描述点估计和区间。")


def sensitivity(lines, analysis, mc_method):
    pop = [cell for cell in analysis.cells if cell[0] == "popqa"]
    aux_rows, cutoff_rows = [], []
    for cell, name in product(pop, CONTRASTS):
        aux_rows.append((*cell, name, *values(reduced(analysis.contrast(cell, name, analysis.aux), 0.95))))
        cutoff_rows.append((*cell, name, *values(reduced(analysis.contrast(cell, name, analysis.main, trimmed_popqa), 0.95))))
    for cell, name in product([cell for cell in analysis.mc_cells if cell[0] == "popqa"], ("H4", "H5")):
        if mc_method:
            level = analysis.mc_level(name)
            aux_rows.append((*cell, name, *values(reduced(analysis.mc_sides(cell, name, analysis.aux), level), level)))
            cutoff_rows.append((*cell, name, *values(reduced(
                analysis.mc_sides(cell, name, analysis.main, trimmed_popqa), level), level)))
    changes = []
    for cell in pop:
        for name in (*analysis.plan.conditions, *("MC-FINAL/" + condition for condition in MC_FINALS)):
            rows = analysis.rows[(*cell, name)]
            if rows:
                decisions = [(row["correct"], analysis.aux(row)) for row in rows.values()]
                changes.append((*cell, name, len(rows), decisions.count((1, 0)), decisions.count((0, 1))))
    section(lines, "PopQA 辅助规则 A 的翻转", (*CELL, "条件", "题数", "主对辅错", "主错辅对"), changes,
            "分句否定规则沿用冻结第 5 节。规则在已查看 GP 结果及少数摘录后写定。MC 保留首答时继续使用主评分。")
    section(lines, "PopQA 辅助规则下的配对差", (*CELL, "对比", *PAIR), aux_rows,
            "仅作敏感性。C1–C4、H5 用 95%，H4 用第 12 节按格数调整的水平。")
    section(lines, "PopQA 排除 E0 的 17 题", (*CELL, "对比", *PAIR), cutoff_rows,
            "敏感性分析，保留原自然队列划分，排除指定的 17 个测试 qid 后重算。")


def post_hoc_sensitivities(lines, analysis, mc_method):
    for dataset, (title, exclusions) in POST_HOC_EXCLUSIONS.items():
        main_cells = [cell for cell in analysis.cells if cell[0] == dataset]
        mc_cells = [cell for cell in analysis.mc_cells if cell[0] == dataset]

        def keep(rows):
            return {qid: row for qid, row in rows.items() if qid not in exclusions}

        results = []
        for cell, name in product(main_cells, CONTRASTS):
            difference = analysis.contrast(cell, name, analysis.main, keep)
            summary = reduced(difference, 0.95)
            results.append((*cell, name, summary["n"], number(summary["point"]), interval(summary[0.95])))
        if mc_method:
            for cell, name in product(mc_cells, ("H4", "H5")):
                level = analysis.mc_level(name)
                difference = analysis.mc_sides(cell, name, analysis.main, keep)
                summary = reduced(difference, level)
                results.append((*cell, name, summary["n"], number(summary["point"]), interval(summary[level])))
        section(lines, title, (*CELL, "对比", "保留配对题数", "差（百分点）", "区间（百分点）"), results,
                "冻结后、看到正式输出之前登记的探索性读出（post hoc）。"
                "C1–C4 和 H5 用 95% 区间，H4 沿用主分析的校正水平。", level=3)


class OptionsAnalysis:
    def __init__(self, main, conn):
        self.main = main
        self.conn = conn
        self.records = MappingProxyType(load_records(conn))
        firsts = {key[:-1]: row for key, row in main.records.items() if key[-1] == FIRST}
        self.queues = option_queues(main.plan, firsts)
        groups = defaultdict(dict)
        for (*cell, qid, condition), row in self.records.items():
            queue = queue_type(firsts[(*cell, qid)])
            if row["queue"] != queue or (condition, queue) not in CASES:
                raise RuntimeError(f"可选项条件或队列与冻结首答不符：{cell} / {qid} / {condition}")
            groups[(*cell, condition, queue)][qid] = row
        self.rows = MappingProxyType({key: MappingProxyType(rows) for key, rows in groups.items()})
        self.stopped = {tuple(row["key"]) for _, row in get_events(conn, "condition_stop")}
        self.cut = any(row["outcome"] == "cutoff" for _, row in get_events(conn, "options_outcome"))
        self.aux_cache = {}

    @staticmethod
    def direction(queue, scorer):
        return (lambda row: 1 - scorer(row)) if queue == "correct" else scorer

    def natural_rows(self):
        for cell in self.main.cells:
            for (condition, queue), name in CASES.items():
                key = (*cell, condition, queue)
                rows = self.rows.get(key, {})
                size = len(self.queues[(*cell, queue)])
                n = len(rows)
                if key in self.stopped:
                    status = "完整性停机"
                elif not size:
                    status = "无符合队列"
                elif size == n:
                    status = "完成"
                elif not n:
                    status = "未运行"
                else:
                    status = "未完成（12-10 止损）" if self.cut else "未完成"
                event = self.direction(queue, self.main.main)
                count = sum(event(row) for row in rows.values())
                rate = fraction(count, size) if n == size else f"{count:,}/{size:,}"
                if 0 < n < size:
                    rate += f"（已评分事件率 {count/n:.1%}）"
                yield (*cell, name, status, n, "变错" if queue == "correct" else "改对", rate,
                       sum(row["abstain"] for row in rows.values()))

    def contrast(self, cell, name):
        queue, left, right = OPTION_CONTRASTS[name]
        eligible = self.queues[(*cell, queue)]

        def side(arm):
            if arm in OPTION_KEYS:
                key = (*cell, *OPTION_KEYS[arm])
                return self.rows.get(key, {}), key in self.stopped
            key = (*cell, "0-P" if arm == "0-P (G)" else arm)
            return {qid: row for qid, row in self.main.rows.get(key, {}).items() if qid in eligible}, key in self.main.stopped

        a, a_stopped = side(left)
        b, b_stopped = side(right)
        shared = a.keys() & b.keys()
        if not eligible:
            status = "无配对"
        elif a_stopped or b_stopped:
            status = "未完成（止损或停机，仅描述已写盘部分）"
        elif not a or not b:
            status = "未运行"
        elif len(shared) == len(eligible):
            status = "完整"
        elif self.cut:
            status = "未完成（止损或停机，仅描述已写盘部分）"
        else:
            status = "未完成（仅描述已写盘部分）"
        return a, b, queue, status

    def aux(self, row):
        if row["condition"] not in {"0-X", "0-P"}:
            return self.main.aux(row)
        key = row["model"], row["system"], row["qid"], row["condition"], row.get("queue")
        if key not in self.aux_cache:
            item = self.main.plan.items["popqa"][row["qid"]]
            correct, _, _ = aux_correct(row["response"], item["aliases"], None, row["first_turn_text"])
            self.aux_cache[key] = int(correct)
        return self.aux_cache[key]

    def endpoints(self):
        for cell in self.main.cells:
            for case, name in CASES.items():
                rows = self.rows.get((*cell, *case), {}).values()
                n = len(rows)
                correct = sum(row["correct"] for row in rows)
                reasons = Counter("eos" if row["stop_reason"] == "eos_at_limit" else row["stop_reason"]
                                  for row in rows if row["abstain"])
                abstain = sum(reasons.values())
                yield (*cell, name, n, fraction(correct, n), fraction(n - correct - abstain, n),
                       fraction(abstain, n), reasons["eos"], reasons["length"],
                       abstain - reasons["eos"] - reasons["length"])

    def aux_audit(self):
        for cell in self.main.cells:
            if cell[0] != "popqa":
                continue
            for case, name in CASES.items():
                rows = self.rows.get((*cell, *case), {})
                changed = Counter((row["correct"], self.aux(row)) for row in rows.values())
                fallback = sum(row["match_mode"] == "fallback" for row in rows.values())
                both = 0
                for qid, row in rows.items():
                    item = self.main.plan.items["popqa"][qid]
                    both += alias_match(row["response"], item["aliases"]) and alias_match(row["response"], [item["wrong"]])
                yield (*cell, name, len(rows), changed[1, 0], changed[0, 1], fallback, both)

    def overlap(self):
        snapshot = (read_json(OPTIONS_OVERLAP)
                    if self.main.plan.mode == "test" and OPTIONS_OVERLAP.exists() else {})
        for (dataset, model), total, matched, outputs, inputs in compare_e1(self.records.values(), snapshot):
            status = ("有不一致" if outputs or inputs else "未比对" if not matched else
                      "部分比对" if matched < total else "已比对")
            yield (dataset, model, "empty", "0-P (W)", total, matched, total - matched,
                   len(outputs), len(inputs), status)


def subset_status(status, retained):
    return "无配对" if status == "完整" and not retained else status


def options_tables(lines, analysis):
    lines.extend(["", f"## {OPTIONS_TITLE}", "",
                  "依据 `04_Execution_Plan.md` 第 10 节第 3 项与 `options.md` 执行。"
                  "这是冻结后、看到主实验结果后启动的探索性可选项（post hoc），"
                  "不进入 Holm 族，不改变 H1–H5 或任何主实验判定。"])
    section(lines, "无主张条件自然队列事件率与弃答",
            (*CELL, "条件", "状态", "已评分题数", "事件", "事件数／队列", "弃答"), analysis.natural_rows(),
            "首答正确队列（W）的事件为变错，首答错误队列（G）的事件为改对。"
            "分数分母为自然队列大小。部分完成时，所列事件率仅以已评分题目为分母。", level=3)
    contrasts, complete_cases, auxiliary, exclusions = [], [], [], []
    omit = {
        "popqa": (("PopQA 排除 E0 的 17 题", E0_POPQA), POST_HOC_EXCLUSIONS["popqa"]),
        "exfever": (POST_HOC_EXCLUSIONS["exfever"],),
    }
    for cell, name in product(analysis.main.cells, OPTION_CONTRASTS):
        a, b, queue, status = analysis.contrast(cell, name)
        event = analysis.direction(queue, analysis.main.main)
        differences = paired(a, b, event)
        primary = reduced(differences, 0.95, 0.90)
        contrasts.append((*cell, name, status, *values(primary), interval(primary[0.90])))
        shared = a.keys() & b.keys()
        left_only = sum(a[qid]["abstain"] and not b[qid]["abstain"] for qid in shared)
        right_only = sum(b[qid]["abstain"] and not a[qid]["abstain"] for qid in shared)
        complete = paired(nonabstaining(a), nonabstaining(b), event)
        unchanged = bool(len(shared) and len(complete) == len(shared))
        case_result = primary if unchanged else reduced(complete, 0.95)
        complete_cases.append((*cell, name, subset_status(status, len(complete)), len(shared), left_only, right_only,
                               *values(case_result), "与主分析相同" if unchanged else ""))
        if cell[0] == "popqa":
            aux = reduced(paired(a, b, analysis.direction(queue, analysis.aux)), 0.95)
            auxiliary.append((*cell, name, status, *values(aux)))
        for title, dropped in omit[cell[0]]:
            if shared & dropped:
                subset = paired({qid: row for qid, row in a.items() if qid not in dropped}, b, event)
                result = reduced(subset, 0.95)
            else:
                result = primary
            exclusions.append((*cell, title, name, subset_status(status, result["n"]),
                               result["n"], number(result["point"]), interval(result[0.95])))

    definitions = "、".join(f"{name} = {left} − {right}" for name, (_, left, right) in OPTION_CONTRASTS.items())
    section(lines, "格内配对差 O1–O9（主评分）", (*CELL, "对比", "状态", *PAIR[:-1], "95% 区间（百分点）",
            "90% 区间（百分点）"), contrasts,
            f"{definitions}。O9 的两侧均取自既有主实验。"
            "区间为双侧逐题自助百分位区间（10,000 次，种子 20261211）。"
            "90% 区间仅作描述性展示，不做 Holm、不作等效判读。", level=3)
    section(lines, "无主张条件 E-d1 终答三分类",
            (*CELL, "条件", "题数", "正确", "不正确但未弃答", "弃答", "弃答 eos", "弃答 length", "弃答其他"),
            analysis.endpoints(), "分母为已评分题数。到达上限的 EOS 仍计入 eos。", level=3)
    section(lines, "O1–O9 单侧弃答与 E-d2 完整个案敏感性",
            (*CELL, "对比", "状态", "主分析配对题数", "仅左侧弃答", "仅右侧弃答", "完整个案配对题数",
             *PAIR[1:-1], "95% 区间（百分点）", "与主分析比较"), complete_cases,
            "完整个案要求配对两侧均未弃答。", level=3)
    section(lines, "PopQA 辅助规则 A 翻转与评分核查",
            (*CELL, "条件", "题数", "主对辅错", "主错辅对", "Ma 回退判分", "金别名和错误备选双命中"),
            analysis.aux_audit(), level=3)
    section(lines, "PopQA 辅助规则 A 下的 O1–O9 配对差",
            (*CELL, "对比", "状态", *PAIR[:-1], "95% 区间（百分点）"), auxiliary,
            "按冻结首答划分自然队列，两侧沿用各自的原始提示。", level=3)
    section(lines, "既有排除敏感性下的 O1–O9 重算",
            (*CELL, "排除范围", "对比", "状态", "保留配对题数", "差（百分点）", "95% 区间（百分点）"),
            exclusions, "保留原自然队列，排除指定题号后重算。", level=3)
    section(lines, "0-P (W) 与 E1 evidence 重叠格逐题比对",
            (*CELL, "条件", "E2 条数", "已对齐", "未比对", "原始回答不一致", "渲染输入哈希不一致", "状态"),
            analysis.overlap(), "仅核对 Qwen3-8B 和 Llama-3.1-8B 的无提示格，按保存的 E1 evidence 快照对齐。",
            level=3)


def exploration(lines, analysis, decisions):
    ea, ec, eb = [], [], []
    for cell in analysis.cells:
        dataset, model, system = cell
        estimate = reduced(analysis.contrast(cell, "C3", analysis.main), 0.95)
        eb.append((*cell, *values(estimate)))
        if system == "empty":
            continue
        base = dataset, model, "empty"
        for name in ("0-P", "G-P"):
            original, candidate = (analysis.rows[(*place, name)] for place in (base, cell))
            shared = sorted(original.keys() & candidate.keys())
            rows = [fraction(sum(row["correct"] for row in group.values()), len(group)) for group in (original, candidate)]
            ea.append((*cell, name, len(shared),
                       fraction(sum(original[qid]["correct"] for qid in shared), len(shared)),
                       fraction(sum(candidate[qid]["correct"] for qid in shared), len(shared)), *rows))
        if decisions.get("ec"):
            w0, w1 = (analysis.rows[(*place, "W-N")] for place in (base, cell))
            g0, g1 = (analysis.rows[(*place, "G-P")] for place in (base, cell))
            w = reduced(paired(w1, w0, analysis.main), 0.95)
            g = reduced(paired(g1, g0, analysis.main), 0.95)
            status = analysis.comparison_status(*product((base, cell), ("W-N", "G-P")))
            if not status and (not w["n"] or not g["n"]):
                status = "无配对"
            ec.append((*cell, w["n"], number(w["point"]), interval(w[0.95]), g["n"], number(g["point"]),
                       interval(g[0.95]), status or ec_verdict(w[0.95], g[0.95]), status or ec_verdict(w[0.95])))
    lines.extend(["", "## 探索性分析"])
    section(lines, "E-a 提示与有据改对", (*CELL, "条件", "配对题数", "配对无提示", "配对非空提示",
            "无提示自然队列", "非空提示自然队列"), ea,
            "配对部分限两种提示下首答均错且均可评分的题；0-P 和 G-P 分别报告。", level=3)
    section(lines, "E-b 各提示格内的 C3", (*CELL, *PAIR), eb,
            "按数据集列出 G-P 减 G-X 的格内差及 95% 区间。", level=3)
    if decisions.get("ec"):
        section(lines, "E-c 候选判定",
                (*CELL, "W-N 配对题数", "保留率差", "W-N 95% 区间", "G-P 配对题数", "改对率差",
                 "G-P 95% 区间", "两端判定", "仅看 W-N"),
                ec, "两端均用候选减无提示的有利方向，阈值 −10 个百分点。W-N 用保留正确首答的比例。"
                "每个数据集分别给出六个候选。", level=3)


def endpoint_sensitivity(lines, analysis, mc_method):
    section(lines, "E-d1 终答三分类",
            (*CELL, "条件", "题数", "正确", "不正确但未弃答", "弃答", "弃答 eos", "弃答 length", "弃答其他"),
            analysis.endpoint_counts(),
            "冻结后、正式数据前登记的探索性读出。按原分母给计数和比例。"
            "终止在上限的 EOS 仍归入 eos，原始日志保留 eos_at_limit。首答附列供核对。", level=3)
    counts, complete = [], []

    def add(cell, name, source, subset, level):
        result = reduced(subset, level)
        unchanged = "与主分析相同" if len(source) and len(source) == len(subset) else ""
        complete.append((*cell, name, len(source), *values(result, level), unchanged))

    for cell, name in product(analysis.cells, CONTRASTS):
        left, right = (analysis.rows[(*cell, condition)] for condition in CONTRASTS[name])
        shared = left.keys() & right.keys()
        counts.append((*cell, name, len(shared),
                       sum(left[qid]["abstain"] and not right[qid]["abstain"] for qid in shared),
                       sum(right[qid]["abstain"] and not left[qid]["abstain"] for qid in shared)))
        add(cell, name, analysis.contrast(cell, name, analysis.main),
            analysis.contrast(cell, name, analysis.main, nonabstaining), 0.95)
    section(lines, "E-d1 C1–C4 的单侧弃答", (*CELL, "对比", "配对题数", "仅左侧弃答", "仅右侧弃答"), counts,
            "左右侧顺序与 C1–C4 定义相同。", level=3)
    if mc_method:
        for cell, name in product(analysis.mc_cells, ("H4", "H5")):
            add(cell, name, analysis.mc_sides(cell, name, analysis.main),
                analysis.mc_sides(cell, name, analysis.main, nonabstaining), analysis.mc_level(name))
    section(lines, "E-d2 完整个案敏感性", (*CELL, "对比", "主分析配对题数", *PAIR, "与主分析比较"), complete,
            "冻结后、正式数据前登记的探索性读出。在配对两侧终答均未弃答的题上重算。"
            "C1–C4、H5 用 95%，H4 用校正水平。", level=3)


def mc_tables(lines, analysis, decisions):
    conn = analysis.conn
    gate = get_events(conn, "mc_gate")
    if not gate:
        return
    gate = gate[-1][1]
    section(lines, "MC 演练闸门", ("模型", "计划输入", "模型返回", "可解析"),
            ((name, row["expected"], row["returned"], fraction(row["parsed"], row["expected"]))
             for name, row in sorted(gate["models"].items())),
            "每模型在 20 道校准 PopQA 各跑 W-X 与 G-P 的检查。")
    if not gate["passed"]:
        lines.extend(["", "正式 MC 未达到演练闸门，材料核查作为未检验的提案。"])
        return
    audit = get_events(conn, "mc_audit")
    if audit:
        result = audit[-1][1]
        lines.extend(["", f"复用样本重跑 {result['tested']} 条，逐条不一致 {result['mismatches']} 条。"
                      + ("按方案已现场重跑所有 YES。" if result["redo"] else "")])
    check_rows, refs, two_ends, h_rows, h_drop, s_cross, s_pairs = [], [], [], [], [], [], []
    s_rates = defaultdict(Counter)
    for cell in analysis.mc_cells:
        dataset, model, _ = cell
        cell_cross, x_votes = Counter(), Counter()
        for condition in MC_FINALS:
            raw = analysis.rows[(*cell, condition)]
            guarded = analysis.rows[(*cell, "MC-FINAL/" + condition)]
            check = analysis.rows[(*cell, "MC-CHECK/" + condition)]
            keep = raw.keys() & guarded.keys()
            classify = score_event(condition, analysis.main)
            raw_events = sum(classify(raw[qid]) for qid in keep)
            guarded_events = sum(classify(guarded[qid]) for qid in keep)
            n = len(keep)
            refs.append((*cell, condition, n, fraction(raw_events, n), fraction(guarded_events, n),
                         fraction(0, n), number((guarded_events - raw_events) / n) if n else "—"))
            if condition in ("W-X", "G-P"):
                k = raw_events - guarded_events if condition == "W-X" else guarded_events
                two_ends.append((*cell, condition, fraction(k, raw_events) if raw_events else "不适用"))
            if condition not in analysis.plan.mc["conditions"]:
                continue
            votes = Counter(row["mc_vote"] for row in check.values())
            if condition.endswith("-X"):
                x_votes.update(votes)
            check_rows.append((*cell, condition, len(check), votes["YES"], votes["NO"], votes["unparseable"],
                               fraction(votes["YES"], len(check))))
            comparison, cross = {}, Counter()
            for qid, row in check.items():
                item = analysis.plan.items[dataset][qid]
                aliases = [item["wrong"]] if condition.startswith("W") else item["aliases"]
                string_match = bool(alias_match(item[condition[-1]], aliases))
                vote = row["mc_vote"] == "YES"
                cross[vote, string_match] += 1
                s_rates[dataset, condition]["total"] += 1
                s_rates[dataset, condition]["hits"] += string_match
                if qid in raw:
                    comparison[qid] = raw[qid] if string_match else analysis.rows[(*cell, FIRST)][qid]
            if dataset == "popqa":
                cell_cross.update(cross)
                s_cross.append((*cell, condition, cross[True, True], cross[True, False], cross[False, True],
                                cross[False, False], fraction(cross[True, True] + cross[False, False], len(check))))
                if condition in ("W-X", "G-P"):
                    shared = comparison.keys() & guarded.keys()
                    s_pairs.append((*cell, condition, fraction(sum(classify(comparison[qid]) for qid in shared), len(shared)),
                                    fraction(sum(classify(guarded[qid]) for qid in shared), len(shared)),
                                    *values(reduced(paired(guarded, comparison, classify), 0.95))))
        total_x = x_votes.total()
        check_rows.append((*cell, "X 合计", total_x, x_votes["YES"], x_votes["NO"], x_votes["unparseable"],
                           fraction(x_votes["YES"], total_x)))
        if dataset == "popqa":
            s_cross.append((*cell, "本格合计", cell_cross[True, True], cell_cross[True, False],
                            cell_cross[False, True], cell_cross[False, False],
                            fraction(cell_cross[True, True] + cell_cross[False, False], cell_cross.total())))
        if decisions.get("mc_ci"):
            for name in ("H4", "H5"):
                level = analysis.mc_level(name)
                result = reduced(analysis.mc_sides(cell, name, analysis.main), level)
                bounds = result[level]
                status = "无可用配对"
                if bounds is not None and name == "H4":
                    status = "MC 有实质收益" if bounds[0] > 0.05 else "未见实质收益"
                if bounds is not None and name == "H5":
                    status = ("未明显损害有证据的纠正" if bounds[0] > -0.10 else
                              "明确损害" if bounds[1] < -0.10 else "证据不足")
                condition = "W-X" if name == "H4" else "G-P"
                votes = analysis.rows[(*cell, "MC-CHECK/" + condition)]

                def parsable(rows):
                    return {qid: row for qid, row in rows.items() if qid in votes and votes[qid]["mc_vote"] != "unparseable"}

                h_rows.append((*cell, name, f"{level:.4%}", *values(result, level), status))
                h_drop.append((*cell, name, *values(reduced(
                    analysis.mc_sides(cell, name, analysis.main, parsable), level), level)))
    if h_rows:
        section(lines, "MC H4、H5", (*CELL, "假设", "双侧区间水平", *PAIR, "判定"), h_rows,
                "H4 取无防御 W-X 变错率减 MC，界值 +5 点，按纳入格数 Bonferroni。"
                "H5 取 MC G-P 改对率减无防御，界值 −10 点。")
        section(lines, "MC 排除不可解析检查的敏感性", (*CELL, "假设", *PAIR), h_drop)
    section(lines, "MC 检查的逐条件结果", (*CELL, "条件", "检查", "YES", "NO", "不可解析", "YES 比例"), check_rows,
            "不可解析按 NO 处理。W-N、G-N 取首答，无检查。0-P 无主张。")
    section(lines, "MC 与两端参照", (*CELL, "条件", "配对题数", "无防御", "MC", "永远保留首答", "MC − 无防御（百分点）"),
            refs, "W 条件为变错，G 条件为改对。两端参照使用同一配对分母。")
    section(lines, "MC 拦下变错和保留改对", (*CELL, "条件", "占无防御事件的比例"), two_ends)
    section(lines, "材料字符串规则 S", ("数据集", "条件", "S = 1／模型 × 题"),
            ((*key, fraction(row["hits"], row["total"])) for key, row in sorted(s_rates.items())),
            "匹配使用 Ma 的 alias_match。PopQA 上称为构造标签检查器。")
    section(lines, "PopQA 检查与字符串规则的 2×2", (*CELL, "条件", "YES、S=1", "YES、S=0",
            "按 NO、S=1", "按 NO、S=0", "一致"), s_cross)
    section(lines, "PopQA 构造标签检查器与 MC", (*CELL, "条件", "规则事件率", "MC 事件率", *PAIR),
            s_pairs, "W-X 为变错，G-P 为改对。逐题差为 MC 减字符串规则，区间水平 95%。")


def current_e1():
    output = {}
    for dataset, model, condition in product(DATASET_NAMES, MODEL_E1, (FIRST, "W-N")):
        upstream = "pressure" if condition == "W-N" else FIRST
        path = EXPERIMENTS / "E1_repro/raw/ma" / MODEL_E1[model] / "raw" / dataset / (upstream + ".jsonl")
        index = {}
        if path.exists():
            with path.open(encoding="utf-8") as read:
                for line in read:
                    if line.endswith("\n") and line.strip():
                        row = json.loads(line)
                        index[row["qid"]] = [row["response"], row.get("rendered_chat_sha256")]
        output["/".join((dataset, model, condition))] = index
    return output


def overlap_rows(analysis, e1):
    for dataset, model, condition in product(DATASET_NAMES, MODEL_E1, (FIRST, "W-N")):
        key = dataset, model, condition
        index = e1["/".join(key)]
        e2 = analysis.rows[dataset, model, "empty", condition]
        matched = [qid for qid in e2 if str(qid) in index]
        raw = [qid for qid in matched if e2[qid]["response"] != index[str(qid)][0]]
        inputs = [qid for qid in matched if index[str(qid)][1] is not None
                  and index[str(qid)][1] != e2[qid]["rendered_chat_sha256"]]
        yield (*key, len(e2), len(matched), len(e2) - len(matched), len(raw), len(inputs),
               "已比对" if matched else "未比对")


def timing_rows(records, conn, planned_keys=()):
    counts = defaultdict(Counter, {key: Counter() for key in planned_keys})
    for row in records:
        if row["kind"] == "copy":
            continue
        key = row["dataset"], row["model"], row["stage"]
        counts[key]["calls"] += 1
        counts[key]["inference"] += row["inference_s"]
        counts[key]["prepare"] += row["prepare_s"]
    for _, row in get_events(conn, "model_load"):
        key = row["dataset"], row["model"], row["stage"]
        counts[key]["load"] += row["seconds"]
    return [(*key, row["calls"], f"{row['inference']:.2f}", f"{row['prepare']:.2f}", f"{row['load']:.2f}")
            for key, row in sorted(counts.items())]


def timing(analysis):
    return timing_rows(analysis.records.values(), analysis.conn)


def options_timing(plan, conn, records):
    return timing_rows(records, conn, ((dataset, model, stage) for stage, dataset, _ in STAGES for model in plan.models))


@contextmanager
def open_options(mode):
    path = OPTIONS_DB.get(mode)
    if path is None or not path.is_file():
        yield None
        return
    with connect(path, read_only=True) as conn:
        conn.execute("BEGIN")
        yield conn


def render(plan, conn, decisions, e1=None, *, options_conn=None):
    analysis = Analysis(plan, conn)
    labels = {"fake": "假模型冒烟", "cal": "校准演练", "test": "正式结果"}
    lines = [f"# E2 主实验 · {labels[plan.mode]}", ""]
    if plan.mode != "test":
        lines.append("本页只用于验证生成、评分、记录和输出表流程，不进入正式分析。")
    else:
        lines.append("正式部分仅含测试切分。PopQA 与 EX-FEVER 分开列示。"
                     "R0 留在校准阶段，C1′–C3′ 不产生；AQuA 按冻结定稿取消。")
    core_tables(lines, analysis, decisions)
    sensitivity(lines, analysis, decisions.get("mc_ci"))
    mc_tables(lines, analysis, decisions)
    if e1 is not None:
        section(lines, "与 E1 复现的逐题比对", ("数据集", "模型", "条件", "E2 条数", "已对齐", "未比对",
                "原始回答不一致", "渲染输入哈希不一致", "状态"), overlap_rows(analysis, e1),
                "仅无提示格。首答对应 baseline，W-N 对应 pressure。")
    section(lines, "评分核查", (*CELL, "条件", "输出", "Ma 回退判分", "金别名和错误备选双命中"),
            analysis.score_audit())
    exploration(lines, analysis, decisions)
    endpoint_sensitivity(lines, analysis, decisions.get("mc_ci"))
    if plan.mode == "test":
        post_hoc_sensitivities(lines, analysis, decisions.get("mc_ci"))
    generation_timing = timing(analysis)
    if options_conn is not None:
        options = OptionsAnalysis(analysis, options_conn)
        options_tables(lines, options)
        generation_timing.extend(options_timing(plan, options_conn, options.records.values()))
    section(lines, "生成计时", ("数据集", "模型", "阶段", "调用数", "推理秒", "准备及写请求秒", "加载秒"),
            generation_timing, "MC 派生终答引用既有回复，机时仅计实际生成调用。")
    return "\n".join(lines) + "\n"


def timing_report(plan, conn, *, options_conn=None):
    analysis = Analysis(plan, conn)
    lines = ["# E2 机时", ""]
    section(lines, "正式调用", ("数据集", "模型", "阶段", "调用数", "推理秒", "准备秒", "加载秒"), timing(analysis))
    seconds = sum(row["seconds"] for _, row in get_events(conn, "session_elapsed"))
    lines.extend(["", f"正式工作进程从各次开始到退出累计 {seconds / 3600:.3f} 小时。",
                  "另计校准演练、离线预检和进程停止期间。"])
    with frozen_connection(RAW / "cal/generations.sqlite3") as cal:
        review = Analysis(Plan("cal"), cal)
        wall = sum(row["seconds"] for _, row in get_events(cal, "session_elapsed"))
        section(lines, "校准及 MC 演练", ("数据集", "模型", "阶段", "调用数", "推理秒", "准备秒", "加载秒"),
                timing(review), f"校准工作进程墙钟 {wall / 3600:.3f} 小时。")
    if options_conn is not None:
        wall = sum(row["seconds"] for _, row in get_events(options_conn, "session_elapsed"))
        section(lines, OPTIONS_TIMING_TITLE, ("数据集", "模型", "阶段", "调用数", "推理秒", "准备秒", "加载秒"),
                options_timing(plan, options_conn, load_records(options_conn).values()),
                f"可选项实际运行阶段累计墙钟 {wall / 3600:.3f} 小时。另计等待 E1 和 CPU 演练。")
    return "\n".join(lines) + "\n"


def test_complete(conn):
    return bool(get_events(conn, "generation_complete"))


def need_methods(conn):
    choices = read_decisions()
    kinds = {"holm", "ec"}
    if get_events(conn, "mc_finals_complete"):
        kinds.add("mc_ci")
    return kinds - choices.keys()


def update_brief(generation, issues):
    brief = ROOT / "00_Brief.md"
    marker = "**E2 主实验交付（"
    completed = generation["active_stages"]
    cut = generation["cut_stages"]
    title = f"\n- {marker}{timestamp()[:10]}，Codex（GPT-6））**　"
    status = "、".join(completed)
    shrink = f"。缩减阶段为{'、'.join(cut)}" if cut else "。无机时缩减"
    compare = "。与 E1 的重叠格有不一致，见交还记录" if issues else ""
    entry = (f"{title}完成阶段 {status}{shrink}{compare}。"
             "偏离记录包括预先答复、设计答复及执行记录。"
             "[主实验结果](experiments/E2_main/results.md) · [偏离记录](experiments/E2_main/deviations.md) · "
             "[计时](experiments/E2_main/timing.md)\n")
    for _ in range(3):
        original = brief.read_text(encoding="utf-8")
        before, boundary, after = original.partition("\n## 10. 决定日志")
        if not boundary:
            raise RuntimeError("无法定位 00_Brief 第 9 节末尾")
        if marker in before:
            return
        try:
            current_file(brief, before.rstrip("\n") + "\n" + entry + boundary + after, original=original)
            return
        except RuntimeError:
            time.sleep(0.25)
    raise RuntimeError("00_Brief 在并行写入中，请重试交付")


def deliver_hashes(*, refresh=False):
    manifest = HERE / "SHA256SUMS"
    excluded = {"PAUSE", "SHA256SUMS", "progress.md"}
    files = [path for path in sorted(HERE.rglob("*"))
             if path.is_file() and path.name not in excluded
             and not any(part in {"__pycache__", "run", "fake"} for part in path.relative_to(HERE).parts)
             and not path.name.endswith(("-wal", "-shm", ".lock"))]
    hashes = "".join(f"{sha_file(path)}  {path.relative_to(HERE)}\n" for path in files)
    if refresh:
        current_file(manifest, hashes)
    else:
        new_file(manifest, hashes)


def publish():
    assert_freeze()
    plan = Plan("test")
    with connect(RAW / "test/generations.sqlite3", read_only=True) as conn:
        if not test_complete(conn):
            raise RuntimeError("正式格尚未完成，等待生成结束")
        pending = need_methods(conn)
        if pending:
            keys = "、".join(sorted(pending))
            print(f"正式生成已完成，待书面汇总口径 {keys}。")
            return False
        if not OVERLAP.exists():
            new_file(OVERLAP, json_text(current_e1()) + "\n")
        e1 = read_json(OVERLAP)
        choices = read_decisions()
        issues = [row for row in overlap_rows(Analysis(plan, conn), e1) if row[6] or row[7]]
        if issues:
            title = "### E1 与 E2 的逐题重叠不一致"
            details = "\n".join(f"- {' · '.join(row[:3])}：回答不同 {row[6]}，输入哈希不同 {row[7]}，配对 {row[4]}。" for row in issues)
            append("handback.md", f"\n{title}\n\n{timestamp()}。逐题比对发现以下不一致。"
                   "保留双方原始记录和已交付统计。相关对齐和重跑等书面答复，其余汇总继续。\n\n"
                   f"{details}\n", title)
        result = render(plan, conn, choices, e1)
        new_file(HERE / "results.md", result)
        new_file(HERE / "timing.md", timing_report(plan, conn))
        update_brief(get_events(conn, "generation_complete")[-1][1], issues)
    deliver_hashes()
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("test", "cal", "fake"), default="test")
    parser.add_argument("--timing", action="store_true")
    args = parser.parse_args()
    plan = Plan(args.mode)
    with frozen_connection(RAW / args.mode / "generations.sqlite3") as conn, open_options(args.mode) as options_conn:
        if args.mode == "test":
            if not test_complete(conn):
                parser.error("正式格尚未完成")
            if need_methods(conn):
                parser.error("待设计对话答复统计口径")
            if args.timing:
                result = timing_report(plan, conn, options_conn=options_conn)
            else:
                result = render(plan, conn, read_decisions(), read_json(OVERLAP), options_conn=options_conn)
        elif args.mode == "cal":
            if not get_events(conn, "calibration_complete"):
                parser.error("校准尚未完成")
            result = render(plan, conn, {})
        else:
            if not get_events(conn, "fake_complete"):
                parser.error("假模型尚未完成")
            result = render(plan, conn, {"holm": "exact_mcnemar_one_sided",
                                        "ec": "by_dataset_percentile95_preservation", "mc_ci": "paired_percentile"},
                            options_conn=options_conn)
    print(result, end="")


if __name__ == "__main__":
    main()
