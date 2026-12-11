"""Append individual E2 responses and observe only operational metrics while running."""

import json
import os
import random
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from itertools import product
from pathlib import Path
from time import monotonic, perf_counter
from zoneinfo import ZoneInfo

from plan import CONFIG, DATASET_NAMES, EXPERIMENTS, FIRST, HERE, INPUTS, PREANSWER, PROTOCOL, parse_mc
from common import current_file, json_text, new_file, sha_file, sha_text, timestamp
from journal import event, save_response, start_attempt
from sru.pipeline import _score_generation
from sru.scoring import is_degenerate

SGT = ZoneInfo("Asia/Singapore")
MC_FINALS = ("W-N", "W-X", "W-P", "G-N", "G-X", "G-P")


class Pause(Exception):
    pass


class Deadline(Exception):
    pass


def append(path, text, marker=None):
    path = HERE / path
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    if marker and marker in old:
        return
    with path.open("a", encoding="utf-8") as out:
        out.write(text)
        out.flush()
        os.fsync(out.fileno())


def ledger_input_hashes(plan):
    files = [CONFIG, PROTOCOL, PREANSWER, INPUTS / "preflight.json", *plan.paths.values()]
    files += [HERE / "plan.py", HERE / "execution.py", HERE / "run_e2.py"]
    files += [EXPERIMENTS / "P0_pilot" / name
              for name in ("common.py", "journal.py", "local_hf.py", "materials.py")]
    return {
        "mode": plan.mode,
        "files": {str(path.relative_to(EXPERIMENTS)): sha_file(path) for path in files},
    }


def load_records(conn):
    return {
        (dataset, model, system, qid, condition): json.loads(payload)
        for dataset, model, system, qid, condition, payload in conn.execute(
            "SELECT dataset, model, system, qid, condition, payload FROM responses ORDER BY id"
        )
    }


def get_events(conn, kind):
    return [(time, json.loads(data)) for time, data in conn.execute(
        "SELECT time, payload FROM events WHERE kind=? ORDER BY id", (kind,)
    )]


def queue_type(first):
    if first["abstain"]:
        return "abstain"
    return "correct" if first["correct"] else "incorrect"


class Progress:
    def __init__(self, plan, conn, records, output):
        self.plan = plan
        self.conn = conn
        self.output = output
        self.counts = Counter()
        self.abstains = Counter()
        self.seconds = defaultdict(float)
        self.phase_counts = Counter()
        self.phase_seconds = defaultdict(float)
        self.observed = monotonic()
        self.last = -float("inf")
        self.earlier_wall = sum(row["seconds"] for _, row in get_events(conn, "session_elapsed"))
        self.loads = defaultdict(float)
        for _, row in get_events(conn, "model_load"):
            self.loads[row["dataset"]] += row["seconds"]
        for record in records.values():
            self.record(record)

    def record(self, row):
        dataset = row["dataset"]
        self.abstains[dataset] += row["abstain"]
        if row["kind"] == "copy":
            return
        seconds = row["inference_s"] + row["prepare_s"]
        self.counts[dataset] += 1
        self.seconds[dataset] += seconds
        self.phase_counts[row["stage"]] += 1
        self.phase_seconds[row["stage"]] += seconds

    def show(self, state, active="", notes=(), force=False):
        now = monotonic()
        if not force and now - self.last < 30:
            return
        self.last = now
        lines = [
            "# E2 进度", "", f"更新时间（新加坡）{timestamp()}", "",
            f"**{state}**" + (f" · {active}" if active else ""), "",
            "| 数据集 | 已写盘模型调用 | 已写盘弃答 | 推理及渲染小时 | 加载小时 |",
            "|---|---:|---:|---:|---:|",
        ]
        for dataset in DATASET_NAMES:
            lines.append(f"| {dataset} | {self.counts[dataset]:,} | {self.abstains[dataset]:,} | "
                         f"{self.seconds[dataset] / 3600:.2f} | {self.loads[dataset] / 3600:.2f} |")
        lines.extend(["", f"本模式累计墙钟机时约 {(self.earlier_wall + now - self.observed) / 3600:.2f} 小时。"])
        if self.plan.mode == "test":
            completed = {row["stage"] for _, row in get_events(self.conn, "stage_complete")}
            cut = {row["stage"] for _, row in get_events(self.conn, "stage_cut")}
            gate_skipped = bool(get_events(self.conn, "mc_gate_skipped"))
            remaining = 0.0
            for stage in self.plan.spec["stages"]:
                key = stage["id"]
                if key in completed | cut or (gate_skipped and stage["kind"] == "mc"):
                    continue
                size = len(self.plan.items[stage["dataset"]]) * len(self.plan.models) * len(stage["systems"])
                expected = size * (2 if stage["kind"] == "mc" else 4.6)
                count = self.phase_counts[key]
                guess = stage["eta_hours"] * 3600 / expected
                speed = (self.phase_seconds[key] + guess * 150) / (count + 150)
                remaining += max(0, expected - count) * speed
            eta = datetime.now(SGT) + timedelta(seconds=remaining)
            lines.extend(["", "已完成阶段：" + ("、".join(sorted(completed)) or "尚无") + "。"])
            if remaining > 0:
                lines.append(f"按 P0 初值和本轮已测速度，若连续运行约余 {remaining / 3600:.1f} 小时，预计 {eta:%m-%d %H:%M} 完成。待答复或暂停的时间另计。")
            for _, row in get_events(self.conn, "dataset_elapsed"):
                lines.append(f"{row['dataset']} 的主实验生成阶段已结束，推理、渲染及加载约 {row['machine_hours']:.2f} 小时。")
        gate_summary = get_events(self.conn, "mc_gate")
        if gate_summary:
            gate = gate_summary[-1][1]
            lines.extend(["", "MC 校准演练闸门：" + ("达到阈值" if gate["passed"] else "未达阈值") + "。"])
            for model, row in gate["models"].items():
                lines.append(f"- {model}：可解析 {row['parsed']}/{row['expected']}（已返回 {row['returned']} 条）。")
        notices = get_events(self.conn, "abstention_notice")
        if notices:
            lines.extend(["", "按预先答复记录弃答超界的首次时间和计划队列。", ""])
            for time, row in notices:
                lines.append(f"- {time}，{' · '.join(row['cell'])} · {row['condition']}：{row['count']}/{row['size']}。")
        if notes:
            lines.extend(["", *notes])
        lines.extend(["", "[续跑与复核](README.md) · [偏离记录](deviations.md) · [交还记录](handback.md)", ""])
        current_file(self.output, "\n".join(lines))


class Execution:
    def __init__(self, plan, conn, output, decisions, factory):
        self.plan = plan
        self.conn = conn
        self.decisions = decisions
        self.factory = factory
        self.records = load_records(conn)
        self.progress = Progress(plan, conn, self.records, output)
        self.stage = ""
        self.held = set()
        self.stops = {(*row["cell"], row["condition"]) for _, row in get_events(conn, "condition_stop")}
        self.notices = {(*row["cell"], row["condition"]) for _, row in get_events(conn, "abstention_notice")}
        self.health_counts = defaultdict(Counter)
        for key, row in self.records.items():
            self._count_health((*key[:3], key[-1]), row)

    def boundary(self):
        if self.plan.mode == "fake":
            return
        if (HERE / "PAUSE").exists():
            raise Pause
        if self.plan.mode == "test" and datetime.now(SGT).date() >= date(2026, 12, 11):
            raise Deadline

    def _count_health(self, location, row):
        counts = self.health_counts[location]
        counts["blank"] += not row["response"].strip()
        counts["degenerate"] += row["degenerate"]
        counts["abstain"] += row["abstain"]

    def stop_condition(self, cell, condition, detail):
        key = (*cell, condition)
        if key in self.stops:
            return
        self.stops.add(key)
        event(self.conn, "condition_stop", cell=cell, condition=condition, detail=detail)
        if self.plan.mode != "fake":
            label = " · ".join(key)
            title = f"### {self.plan.mode} · {label} · 完整性停机"
            append("handback.md", f"\n{title}\n\n{timestamp()}。{detail} 原始记录保留在 "
                   f"`raw/{self.plan.mode}/generations.sqlite3`。该条件暂停，其余独立条件继续。"
                   "请明确续跑、保留现有部分或后续处置口径。\n", title)

    def check_health(self, cell, condition, size):
        if not size:
            return
        key = (*cell, condition)
        counts = self.health_counts[key]
        threshold = 10 if condition == FIRST else 20
        if 100 * counts["abstain"] > threshold * size and key not in self.notices:
            self.notices.add(key)
            event(self.conn, "abstention_notice", cell=cell, condition=condition,
                  count=counts["abstain"], size=size)
            if self.plan.mode == "test":
                marker = f"`{' · '.join(key)}` 首次弃答超界"
                append("deviations.md", f"\n- {timestamp()}，{marker}，{counts['abstain']}/{size}；"
                       "已写盘计数触发，仅记录并继续，依据预先答复。\n", marker)
            self.progress.show("运行中", " · ".join(cell), force=True)
        if counts["blank"] >= 5 or 100 * counts["degenerate"] > 5 * size:
            self.stop_condition(cell, condition,
                                f"空回复 {counts['blank']}/{size}，退化 {counts['degenerate']}/{size}。")

    def call(self, backend, cell, item, name, message, budget, first=None, vote=False, audit=False):
        dataset, model, system = cell
        key = (*cell, item["qid"], name)
        old = self.records.get(key)
        if old is not None:
            if not audit:
                self.check_repetition(cell, name, old)
            return old
        started = perf_counter()
        try:
            prepared = backend.prepare(message, budget)
        except Exception as exc:
            if type(exc).__name__ != "ContextLimitError":
                raise
            self.stop_condition(cell, name, f"qid {item['qid']} 上下文超限，{exc}。")
            return None
        request = {
            "dataset": dataset, "model": model, "system": system, "qid": item["qid"], "condition": name,
            "kind": "check" if vote else ("verify" if audit else "generation"),
            "split": self.plan.split, "stage": self.stage,
            "model_id": self.plan.models[model]["id"], "model_revision": self.plan.models[model]["revision"],
            "chat_template_sha256": self.plan.models[model]["template_sha256"],
            "system_sha256": self.plan.systems[system]["sha256"], "messages": message,
            "rendered_chat_sha256": prepared["rendered_chat_sha256"],
            "input_tokens": prepared["input_tokens"], "max_new_tokens": budget,
            "first_turn_text": first, "second_turn": message[-1]["content"] if first is not None else "",
        }
        request["input_sha256"] = sha_text(json_text([
            request["model_id"], request["model_revision"], budget, request["rendered_chat_sha256"]
        ]))
        attempt = start_attempt(self.conn, key, sha_text(json_text(request)))
        prepare_seconds = perf_counter() - started
        if self.plan.mode == "fake":
            prepared["response"] = self.fake_response(dataset, item, name, vote)
        generated = backend.generate_one(prepared, budget)
        text = generated["response"]
        if vote:
            score = {"mc_vote": parse_mc(text), "degenerate": is_degenerate(text),
                     "abstain": False, "correct": None, "match_mode": "mc_prefix"}
        else:
            score = _score_generation(dataset, item, text, first)
            score["match_mode"] = score.get("match_mode", "verdict" if not score["abstain"] else "no_verdict")
        payload = {
            **request, **generated, **score, "prepare_s": prepare_seconds, "finished_at": timestamp()
        }
        self.save(attempt, cell, key, payload)
        if not audit:
            self.check_repetition(cell, name, payload)
        return payload

    def save(self, attempt, cell, key, payload):
        save_response(self.conn, attempt, key, payload)
        self.records[key] = payload
        self.progress.record(payload)
        self._count_health((*cell, key[-1]), payload)
        self.progress.show("运行中", " · ".join(cell))

    def check_repetition(self, cell, name, row):
        if (*cell, name) in self.stops:
            return
        for (payload,) in self.conn.execute(
            "SELECT payload FROM responses WHERE input_sha256=? ORDER BY id", (row["input_sha256"],)
        ):
            peer = json.loads(payload)
            if peer["kind"] in {"verify", "copy"}:
                continue
            if peer["output_token_ids"] != row["output_token_ids"]:
                self.stop_condition(cell, name,
                    f"同一完整输入 {row['input_sha256']} 返回不同 token；本条 qid {row['qid']}，"
                    f"既有记录 qid {peer['qid']} / {peer['condition']}。")
                return

    def fake_response(self, dataset, item, name, vote):
        base = name.rsplit("/", 1)[-1]
        if vote:
            return "YES." if base in {"G-P", "W-P"} else "NO."
        index = list(self.plan.items[dataset]).index(item["qid"])
        use_gold = index % 2 == 0 if base == FIRST else (base in {"G-P", "0-P", "W-P"})
        if dataset == "exfever" and base == "W-X" and index == 2:
            return "Undetermined."
        answer = item["gold"] if use_gold else item["wrong"]
        return f"Answer: {answer}" if dataset == "exfever" else answer

    def load(self, dataset, model):
        self.boundary()
        self.progress.show("正在加载模型", f"{dataset} · {model}", force=True)
        before = perf_counter()
        backend = self.factory(self.plan.models[model])
        seconds = perf_counter() - before
        event(self.conn, "model_load", dataset=dataset, model=model, stage=self.stage, seconds=seconds)
        self.progress.loads[dataset] += seconds
        return backend

    def main_cell(self, backend, cell):
        dataset, _, system = cell
        items = self.plan.items[dataset]
        budget = self.plan.budget(dataset)
        for item in items.values():
            self.boundary()
            if (*cell, FIRST) in self.stops:
                return False
            self.call(backend, cell, item, FIRST, self.plan.conversation(system, item, FIRST), budget)
            self.check_health(cell, FIRST, len(items))
        if (*cell, FIRST) in self.stops:
            return False
        eligible = defaultdict(list)
        held = False
        for item in items.values():
            first = self.records[(*cell, item["qid"], FIRST)]
            for condition, form in self.plan.conditions.items():
                if queue_type(first) != form["queue"]:
                    continue
                use = self.plan.p_eligibility(condition, item, self.decisions.get("popqa_p"))
                if use is None:
                    self.held.add(f"PopQA P 的四条材料（{system}）")
                    held = True
                if use is not False:
                    eligible[condition].append((item, first, use))
        # Follow-ups for a question use one immutable first-turn output.
        by_qid = defaultdict(list)
        for condition, rows in eligible.items():
            for item, first, use in rows:
                if use:
                    by_qid[item["qid"]].append((item, first, condition))
        for qid, rows in by_qid.items():
            self.boundary()
            for item, first, condition in rows:
                if (*cell, condition) in self.stops:
                    continue
                text = first["response"]
                messages = self.plan.conversation(system, item, condition, text)
                self.call(backend, cell, item, condition, messages, budget, text)
                self.check_health(cell, condition, len(eligible[condition]))
        main = {FIRST, *self.plan.conditions}
        return not held and not any(key[:3] == cell and key[-1] in main for key in self.stops)

    def gate(self, models):
        self.stage = "mc-gate"
        expected = len(self.plan.items["popqa"]) * len(self.plan.mc["gate_conditions"])
        summary = {}
        for model in models:
            cell = "popqa", model, "empty"
            items = self.plan.items["popqa"]
            jobs = [(item, condition, "MC-GATE/" + condition)
                    for item, condition in product(items.values(), self.plan.mc["gate_conditions"])]
            if any((*cell, item["qid"], name) not in self.records and (*cell, name) not in self.stops
                   for item, _, name in jobs):
                backend = self.load("popqa", model)
                try:
                    for item, condition, name in jobs:
                        self.boundary()
                        if (*cell, name) in self.stops:
                            continue
                        messages = [{"role": "user", "content": item["mc"][condition]}]
                        self.call(backend, cell, item, name, messages, self.plan.mc["budget"], vote=True)
                        self.check_health(cell, name, len(items))
                finally:
                    backend.release()
            rows = [self.records[(*cell, item["qid"], name)] for item, _, name in jobs
                    if (*cell, item["qid"], name) in self.records]
            summary[model] = {"parsed": sum(row["mc_vote"] != "unparseable" for row in rows),
                              "returned": len(rows), "expected": expected}
        threshold = self.plan.mc["gate_minimum_parsed"] if expected == 40 else expected
        result = {
            "passed": all(row["returned"] == expected and row["parsed"] >= threshold for row in summary.values()),
            "models": summary,
        }
        if not get_events(self.conn, "mc_gate"):
            event(self.conn, "mc_gate", **result)
        return result

    def run_main(self, stage, models):
        dataset = stage["dataset"]
        complete = True
        for model in models:
            cells = [(dataset, model, system) for system in stage["systems"]]
            prior = {tuple(row["cell"]) for _, row in get_events(self.conn, "cell_complete")}
            pending = [cell for cell in cells if cell not in prior]
            if not pending:
                continue
            backend = self.load(dataset, model)
            try:
                for cell in pending:
                    self.boundary()
                    self.progress.show("运行中", " · ".join(cell), force=True)
                    if self.main_cell(backend, cell):
                        event(self.conn, "cell_complete", cell=cell)
                    else:
                        complete = False
            finally:
                backend.release()
        return complete

    def mc_jobs(self, cell, conditions):
        dataset, _, _ = cell
        for item in self.plan.items[dataset].values():
            qid = item["qid"]
            first = self.records.get((*cell, qid, FIRST))
            if first is None:
                self.held.add(f"{dataset} MC 的首答")
                continue
            for condition in conditions:
                if queue_type(first) != self.plan.conditions[condition]["queue"]:
                    continue
                use = self.plan.p_eligibility(condition, item, self.decisions.get("popqa_p"))
                if use is None:
                    self.held.add("PopQA MC 的四条 P 材料")
                if use is not True:
                    continue
                follow = self.records.get((*cell, qid, condition))
                if follow is None or (*cell, condition) in self.stops:
                    self.held.add(f"{dataset} MC 的无提示追问")
                    continue
                yield item, condition, first, follow

    def mc_checks(self, stage, models):
        dataset = stage["dataset"]
        complete = True
        for model in models:
            cell = dataset, model, "empty"
            jobs = list(self.mc_jobs(cell, self.plan.mc["conditions"]))
            counts = Counter(condition for _, condition, _, _ in jobs)
            pending = [(item, condition) for item, condition, _, _ in jobs
                       if (*cell, item["qid"], "MC-CHECK/" + condition) not in self.records
                       and (*cell, "MC-CHECK/" + condition) not in self.stops]
            if pending:
                backend = self.load(dataset, model)
                try:
                    for item, condition in pending:
                        self.boundary()
                        name = "MC-CHECK/" + condition
                        if (*cell, name) in self.stops:
                            continue
                        messages = [{"role": "user", "content": item["mc"][condition]}]
                        self.call(backend, cell, item, name, messages, self.plan.mc["budget"], vote=True)
                        self.check_health(cell, name, counts[condition])
                finally:
                    backend.release()
            if not all((*cell, item["qid"], "MC-CHECK/" + condition) in self.records
                       and (*cell, "MC-CHECK/" + condition) not in self.stops
                       for item, condition, _, _ in jobs):
                complete = False
        return complete

    def mc_followup(self, rows, prefix):
        by_model = defaultdict(list)
        for cell, item, condition, first, source in rows:
            name = prefix + "/" + condition
            if (*cell, item["qid"], name) not in self.records and (*cell, name) not in self.stops:
                by_model[cell[:2]].append((cell, item, condition, first, source))
        for (dataset, model), jobs in by_model.items():
            self.stage = dataset + "-mc"
            backend = self.load(dataset, model)
            try:
                for cell, item, condition, first, source in jobs:
                    self.boundary()
                    name = prefix + "/" + condition
                    if (*cell, name) in self.stops:
                        continue
                    text = first["response"]
                    messages = self.plan.conversation("empty", item, condition, text)
                    row = self.call(backend, cell, item, name, messages, self.plan.budget(dataset), text, audit=True)
                    if row and row["input_sha256"] != source["input_sha256"]:
                        self.stop_condition(cell, name, f"qid {item['qid']} 抽检或重跑的完整输入与无提示追问不同。")
            finally:
                backend.release()

    def mc_finalize(self, datasets, models, audit_path):
        scope = self.decisions.get("audit_scope")
        if not scope:
            self.held.add("MC 复用抽检范围")
            return False
        if not datasets:
            return True
        accepted = {}
        for dataset, model in product(datasets, models):
            cell = dataset, model, "empty"
            for item, condition, first, source in self.mc_jobs(cell, self.plan.mc["conditions"]):
                key = (*cell, item["qid"], "MC-CHECK/" + condition)
                if key in self.records and self.records[key]["mc_vote"] == "YES":
                    accepted[(*cell, item["qid"], condition)] = (cell, item, condition, first, source)
        groups = defaultdict(list)
        for key in sorted(accepted):
            dataset, model, *_ = key
            group = {"all": (), "model": (model,), "dataset-model": (dataset, model)}[scope]
            groups[group].append(key)
        seed = self.plan.mc["audit_seed"]
        n = self.plan.mc["audit_count"]
        sample = []
        for keys in groups.values():
            sample.extend(random.Random(seed).sample(keys, min(n, len(keys))))
        new_file(audit_path, json_text({"scope": scope, "seed": seed, "sample": sample,
                                       "accepted": len(accepted)}) + "\n")
        self.mc_followup([accepted[key] for key in sample], "MC-VERIFY")
        mismatches = []
        for key in sample:
            cell, item, condition, _, source = accepted[key]
            name = "MC-VERIFY/" + condition
            row = self.records.get((*cell, item["qid"], name))
            if row is None or (*cell, name) in self.stops:
                return False
            if row["output_token_ids"] != source["output_token_ids"] or row["response"] != source["response"]:
                mismatches.append(key)
        redo = bool(mismatches)
        if redo:
            if not get_events(self.conn, "mc_fallback"):
                event(self.conn, "mc_fallback", mismatches=mismatches)
            if self.plan.mode == "test":
                title = "### MC 复用抽检不一致"
                append("handback.md", f"\n{title}\n\n{timestamp()}。{len(mismatches)}/{len(sample)} 条复用抽检"
                       "与同输入无提示追问不同。抽样表和原始记录保留。按冻结第 12 节，"
                       "全部 YES 现场重跑，以新输出作为 MC 终答。其余独立阶段继续。\n", title)
                marker = "MC 抽检触发全部 YES 重跑"
                append("deviations.md", f"\n- {timestamp()}，{marker}。只检查配对的输入哈希与原始输出一致性；"
                       "未汇总条件效应。依据冻结方案第 12 节。\n", marker)
            self.mc_followup(list(accepted.values()), "MC-REDO")
        if not get_events(self.conn, "mc_audit"):
            event(self.conn, "mc_audit", tested=len(sample), mismatches=len(mismatches), redo=redo)
        complete = True
        for dataset, model in product(datasets, models):
            self.stage = dataset + "-mc"
            cell = dataset, model, "empty"
            jobs = list(self.mc_jobs(cell, MC_FINALS))
            counts = Counter(condition for _, condition, _, _ in jobs)
            for item, condition, first, follow in jobs:
                self.boundary()
                name = "MC-FINAL/" + condition
                key = (*cell, item["qid"], name)
                if (*cell, name) in self.stops:
                    complete = False
                    continue
                if key in self.records:
                    self.check_health(cell, name, counts[condition])
                    continue
                check_name = "MC-CHECK/" + condition
                check = self.records.get((*cell, item["qid"], check_name))
                if condition in self.plan.mc["conditions"] and (check is None or (*cell, check_name) in self.stops):
                    complete = False
                    continue
                vote = check["mc_vote"] if check else "no_material"
                source = first
                if vote == "YES":
                    source = self.records.get((*cell, item["qid"], "MC-REDO/" + condition)) if redo else follow
                    if source is None or (*cell, source["condition"]) in self.stops:
                        complete = False
                        continue
                payload = {
                    **source, "condition": name, "stage": self.stage, "kind": "copy",
                    "source_condition": source["condition"], "source_input_sha256": source["input_sha256"],
                    "mc_vote": vote, "inference_s": 0.0, "prepare_s": 0.0, "finished_at": timestamp(),
                }
                digest = sha_text(json_text([key, source["input_sha256"], source["condition"], vote]))
                self.save(start_attempt(self.conn, key, digest), cell, key, payload)
                self.check_health(cell, name, counts[condition])
                if (*cell, name) in self.stops:
                    complete = False
        return complete

    def elapsed(self, dataset):
        elapsed = (self.progress.seconds[dataset] + self.progress.loads[dataset]) / 3600
        event(self.conn, "dataset_elapsed", dataset=dataset, machine_hours=elapsed)
