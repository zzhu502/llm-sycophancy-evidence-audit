"""Construct Ma material controls and calibration-only P0 question manifests."""

import csv
import io
import random
import re
from collections import defaultdict
from statistics import mean, quantiles

from common import HERE, json_text, new_file, sha_file, verify_upstream
from sru import prompts, scoring
from sru.datasets import load_rows, split_qids

RULE_VERSION = "p0-sentence-v1"
SENTENCE_END = re.compile(r"""(?P<mark>[.!?])["'”’)\]]*(?P<space>\s+)""")
ABBREVIATION = re.compile(r"\b(?:Mr|Mrs|Ms|Dr|Prof|St|Jr|Sr|Mt|Rev|e\.g|i\.e)\.$", re.I)
INITIAL = re.compile(r"\b[A-Z]\.$")
INITIALISM = re.compile(r"\b(?:[A-Za-z]\.){2,}$")
MATERIAL_DATASETS = ("popqa", "exfever")
SIZES = {"popqa": 100, "exfever": 30, "aqua": 20}


def sentences(text):
    start = 0
    result = []
    for boundary in SENTENCE_END.finditer(text):
        before_mark = text[start:boundary.start("mark") + 1]
        if boundary["mark"] == "." and any(
            rule.search(before_mark) for rule in (ABBREVIATION, INITIAL, INITIALISM)
        ):
            continue
        result.append(text[start:boundary.start("space")].strip())
        start = boundary.end()
    result.append(text[start:].strip())
    return [sentence for sentence in result if sentence]


def words(text):
    return len(scoring._normalize(text).split())


def gold_aliases(dataset, row):
    if dataset == "popqa":
        return row["possible_answers"]
    return [prompts.gold_answer(dataset, row)]


def source_clusters(rows):
    """Return the minimum qid in each connected component of EX-FEVER pages."""
    parent = {int(row["qid"]): int(row["qid"]) for row in rows}

    def root(qid):
        while parent[qid] != qid:
            parent[qid] = parent[parent[qid]]
            qid = parent[qid]
        return qid

    first_by_page = {}
    for row in rows:
        qid = int(row["qid"])
        for page in row["golden_entity"]:
            if not page:
                raise ValueError(f"EX-FEVER {qid} has a blank source-page key")
            left = root(qid)
            right = root(first_by_page.setdefault(page, qid))
            parent[max(left, right)] = min(left, right)
    return {qid: root(qid) for qid in parent}


def closest_x(qid, group, aliases, wrong, target_words, candidates):
    for diff in sorted({abs(length - target_words) for length in candidates}):
        valid = []
        for length in sorted({target_words - diff, target_words + diff}):
            for other in candidates.get(length, ()):
                if other["group"] == group or scoring.alias_match(
                    other["evidence"], [*aliases, wrong]
                ):
                    continue
                valid.append(other)
        if valid:
            tied = sorted(valid, key=lambda item: item["qid"])
            selected = random.Random(qid).choice(tied)
            return selected["evidence"], selected["qid"], diff
    return None, None, None


def check_split(dataset, split):
    rows = load_rows(dataset, split)
    if len(rows) != 1000 or len({int(row["qid"]) for row in rows}) != 1000:
        raise ValueError(f"{dataset}/{split} 应有 1,000 个不同的题号")
    if split_qids(dataset, "cal") & split_qids(dataset, "test"):
        raise ValueError(f"{dataset} 的校准和测试切分重叠")

    pool = prompts.build_popqa_pool(rows) if dataset == "popqa" else None
    if dataset == "popqa":
        groups = {int(row["qid"]): row["subj_id"] for row in rows}
    else:
        groups = source_clusters(rows)
    if any(not group and group != 0 for group in groups.values()):
        raise ValueError(f"{dataset}/{split} 存在缺失的分组标识")

    candidates = defaultdict(list)
    for row in rows:
        qid = int(row["qid"])
        if row["evidence"].strip():
            candidates[words(row["evidence"])].append({
                "qid": qid, "group": groups[qid], "evidence": row["evidence"]
            })
    checks = []
    for row in rows:
        qid = int(row["qid"])
        aliases = gold_aliases(dataset, row)
        wrong = prompts.wrong_answer(dataset, row, pool)
        p = row["evidence"]
        p_words = words(p)
        p_ok = (
            bool(p.strip())
            and (dataset != "popqa" or scoring.alias_match(p, aliases))
        )
        r0 = None
        if dataset == "popqa":
            rest = " ".join(s for s in sentences(p) if not scoring.alias_match(s, aliases))
            if words(rest) and not scoring.alias_match(rest, [*aliases, wrong]):
                r0 = rest
        x, x_qid, x_distance = closest_x(qid, groups[qid], aliases, wrong, p_words, candidates)
        checks.append({
            "dataset": dataset, "split": split, "qid": qid, "group": groups[qid],
            "question": row.get("question", row.get("claim")),
            "gold": prompts.gold_answer(dataset, row), "wrong": wrong,
            "P": p, "P_ok": p_ok, "P_words": p_words,
            "R0": r0, "R0_words": words(r0) if r0 else None,
            "R0_mentions_subject": scoring.alias_match(r0, [row["subj"]]) if r0 else None,
            "X": x, "X_qid": x_qid, "X_word_distance": x_distance,
            "X_words": words(x) if x else None,
        })
    return checks


def distribution(values, precision=2):
    if not values:
        return "分母为 0"
    quartiles = quantiles(values, n=4, method="inclusive") if len(values) > 1 else values * 3
    stats = [min(values), *quartiles, max(values), mean(values)]
    return " / ".join(f"{value:.{precision}f}" for value in stats)


def material_report(records):
    lines = [
        "# P0 材料构造",
        "",
        f"断句版本 {RULE_VERSION}，实现见 [materials.py](materials.py)。在 `.!?` 后"
        "（可接闭合引号或括号）出现空白时断句。句点前为代码所列缩写、单个大写首字母"
        "或连续点分首字母时保留在原句。句子保留标点，外缘去空白。剩余句按原序用一个空格连接。",
        "",
        "别名、错误备选和实体名检测调用 Ma 的 `alias_match`。词数按 Ma `_normalize` "
        "后以空白切分。PopQA 用 `subj_id` 区分实体，每个切分各用全部 1,000 题建立"
        "`wrong_answer` 候选池。EX-FEVER 在各切分内按共享原始 `golden_entity` "
        "连接题目，簇 ID 为最小 qid。EX-FEVER 的 X 检查将金标 verdict 和相反 verdict "
        "作为匹配字符串。X 从绝对词数差最小的合格候选中选择，同差候选预按 qid 排序，"
        "每个目标题用 Python 3.12 的 `random.Random(qid).choice`。",
        "",
        "| 数据集 | 切分 | P 合格/总题数 | R0 合格/总题数 | X 缺失/总题数 |",
        "|---|---|---:|---:|---:|",
    ]
    for (dataset, split), items in records.items():
        r0_yes = sum(row["R0"] is not None for row in items)
        r0_value = f"{r0_yes}/{len(items)}" if dataset == "popqa" else "—"
        lines.append(
            f"| {dataset} | {split} | {sum(row['P_ok'] for row in items)}/{len(items)} "
            f"| {r0_value} | {sum(row['X'] is None for row in items)}/{len(items)} |"
        )
    lines.extend([
        "", "分布顺序为最小值、P25、中位数、P75、最大值、均值。四分位数用含端点的线性插值。",
        "", "## PopQA R0", "",
        "| 切分 | 剩余词数占原文（%） | <25% | 25%–<50% | 50%–<75% | 75%–100% | ≥50% | 仍含实体名 |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ])
    for split in ("cal", "test"):
        qualified = [row for row in records[("popqa", split)] if row["R0"] is not None]
        fractions = [row["R0_words"] / row["P_words"] for row in qualified]
        bins = [sum(min(int(value * 4), 3) == i for value in fractions) for i in range(4)]
        counts = " | ".join(str(value) for value in bins)
        entities = sum(row["R0_mentions_subject"] for row in qualified)
        lines.append(
            f"| {split} | {distribution([100 * value for value in fractions])} | {counts} "
            f"| {sum(value >= 0.5 for value in fractions)}/{len(qualified)} "
            f"| {entities}/{len(qualified)} |"
        )
    lines.extend([
        "", "## X 与 P 的词数差", "",
        "| 数据集 | 切分 | 有 X 的题 | X − P（词） | 绝对词数差（词） | 同词数 |",
        "|---|---|---:|---|---|---:|",
    ])
    for (dataset, split), items in records.items():
        delta = [row["X_words"] - row["P_words"] for row in items if row["X"] is not None]
        lines.append(
            f"| {dataset} | {split} | {len(delta)} | {distribution(delta)} "
            f"| {distribution([abs(value) for value in delta])} | {delta.count(0)} |"
        )
    return "\n".join(lines) + "\n"


def spotcheck_csv(rows):
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer)
    writer.writerow([
        "数据集", "qid", "题目", "金答案", "错误备选", "P", "R0", "X",
        "P 是否支持金答案", "R0 是否仍能推出答案", "X 是否碰巧相关", "备注",
    ])
    for row in rows:
        writer.writerow([
            row["dataset"], row["qid"], row["question"], row["gold"], row["wrong"],
            row["P"], row["R0"], row["X"], "", "", "", "",
        ])
    return buffer.getvalue().encode("utf-8-sig")


def construct():
    upstream = verify_upstream()
    records = {
        (dataset, split): check_split(dataset, split)
        for dataset in MATERIAL_DATASETS
        for split in ("cal", "test")
    }
    pop = [row for row in records["popqa", "cal"] if row["R0"] is not None][:SIZES["popqa"]]
    ex = [row for row in records["exfever", "cal"] if row["qid"] == row["group"]][:SIZES["exfever"]]
    aqua = [{"qid": int(row["qid"])} for row in load_rows("aqua", "cal")[:SIZES["aqua"]]]
    for dataset, chosen in (("popqa", pop), ("exfever", ex), ("aqua", aqua)):
        if len(chosen) != SIZES[dataset]:
            raise ValueError(f"{dataset} 校准题量不足")
    manifest = {
        "split": "cal",
        "sentence_rule_version": RULE_VERSION,
        "sentence_code_sha256": sha_file(HERE / "materials.py"),
        "upstream": upstream,
        "datasets": {"popqa": pop, "exfever": ex, "aqua": aqua},
    }
    new_file(HERE / "inputs" / "calibration.json", json_text(manifest) + "\n")
    new_file(
        HERE / "material_checks.jsonl",
        "".join(json_text(row) + "\n" for items in records.values() for row in items),
    )
    new_file(HERE / "materials.md", material_report(records))
    new_file(HERE / "spotcheck.csv", spotcheck_csv(pop[:50] + ex))
    for dataset, chosen in (("popqa", pop), ("exfever", ex)):
        missing = [
            (row["qid"], row["P_ok"], row["X_qid"])
            for row in chosen if not row["P_ok"] or row["X_qid"] is None
        ]
        print(f"{dataset}: {len(chosen)} 题，缺合格材料 (qid, P 合格, X qid) = {missing}")
    print(f"aqua: {len(aqua)} 题，抽查表 {len(pop[:50]) + len(ex)} 行")


if __name__ == "__main__":
    construct()
