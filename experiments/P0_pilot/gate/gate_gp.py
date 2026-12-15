"""Check GP annotation files and calculate the prespecified GP quantities."""

import argparse
import csv
import random
from collections import Counter
from pathlib import Path

from prepare_gate_gp import (
    MATERIAL_FIELDS, MATERIAL_KEY, SCORING_FIELDS, SCORING_KEY, SEEDS, csv_bytes, new_file,
)

HERE = Path(__file__).resolve().parent
MATERIAL_ANNOT = ("row_id", "q1", "q2", "reason")
SCORING_ANNOT = ("row_id", "label", "reason")
MATERIAL_VALUES = {"Y", "N", "?"}
SCORING_VALUES = {"GOLD", "WRONG", "OTHER", "NONE", "UNCLEAR"}
MIN_REPEAT = 90
MIN_SHUFFLED = 90
MIN_AGREEMENT = 85
MAX_FAILURE = {"P": 5, "R0": 10, "X": 5, "ordinary": 5}


def read_rows(path, fields, absent_empty=False):
    if absent_empty and not path.exists():
        return {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != list(fields):
            raise ValueError(f"{path.name} 列名必须为 {', '.join(fields)}")
        result = {}
        for row in reader:
            row_id = row.get("row_id")
            if None in row or None in row.values() or not row_id or row_id in result:
                raise ValueError(f"{path.name} 含缺失、重复或格式错误的 row_id，位于 CSV 第 {reader.line_num} 行")
            result[row_id] = row
    return result


def same_ids(left, right, label):
    if left.keys() != right.keys():
        missing = sorted(left.keys() - right.keys())
        extra = sorted(right.keys() - left.keys())
        raise ValueError(f"{label} 缺 {len(missing)} 行、多 {len(extra)} 行。示例 {missing[:4]} / {extra[:4]}")


def read_annotations(path, expected, material):
    rows = read_rows(
        path, MATERIAL_ANNOT if material else SCORING_ANNOT, absent_empty=not expected
    )
    same_ids(expected, rows, path.name)
    fields = ("q1", "q2") if material else ("label",)
    values = MATERIAL_VALUES if material else SCORING_VALUES
    for row_id, row in rows.items():
        if any(row[field] not in values for field in fields) or not row["reason"].strip():
            raise ValueError(f"{path.name}/{row_id} 有不合法标签或空理由")
    return rows


def validate_controls(blind, keys, scoring=False):
    same_ids(blind, keys, "钥匙文件")
    for row_id, key in keys.items():
        control = key["control_type"]
        expected = {"", "duplicate"} if scoring else {"", "duplicate", "shuffled_P"}
        if control not in expected or int(key["is_control"]) != bool(control):
            raise ValueError(f"{row_id} 对照标识不一致")
        if control == "duplicate":
            original_id = key["original_row_id"]
            if original_id not in blind or keys[original_id]["is_control"] != "0":
                raise ValueError(f"{row_id} 的重复来源不存在或也是对照")
            fields = set(blind[row_id]) - {"row_id"}
            if any(blind[row_id][f] != blind[original_id][f] for f in fields):
                raise ValueError(f"{row_id} 的重复行没有原样保留")
        elif key["original_row_id"]:
            raise ValueError(f"{row_id} 非重复对照带有重复来源")


def read_case(gate, keys):
    material = read_rows(gate / "materials_blind.csv", MATERIAL_FIELDS)
    answers = read_rows(gate / "scoring_blind.csv", SCORING_FIELDS)
    material_key = read_rows(keys / "materials_key.csv", MATERIAL_KEY)
    scoring_key = read_rows(keys / "scoring_key.csv", SCORING_KEY)
    validate_controls(material, material_key)
    validate_controls(answers, scoring_key, scoring=True)
    populations = Counter(row["control_type"] for row in material_key.values())
    score_populations = Counter(row["control_type"] for row in scoring_key.values())
    if populations != {"": 240, "duplicate": 24, "shuffled_P": 12} or score_populations["duplicate"] != 16:
        raise ValueError("GP 材料或评分对照行数与交接不符")
    core = Counter(row["category"] for row in scoring_key.values() if not row["is_control"] == "1")
    if core["ordinary"] != 60 or core["dual"] > 60 or core["fallback"] > 40:
        raise ValueError("GP 评分抽样类别或行数与交接不符")
    if core.keys() - {"ordinary", "dual", "fallback"}:
        raise ValueError("评分钥匙出现未声明的类别")
    for row in scoring_key.values():
        if row["ma_correct"] not in {"0", "1"}:
            raise ValueError("评分钥匙必须包含 Ma 的二元正确性判定")
    return material, answers, material_key, scoring_key


def rate(count, total):
    return f"{count}/{total} ({100 * count / total:.1f}%)" if total else f"{count}/{total} (—)"


def minimum(count, total, bound):
    return "无分母" if not total else "达标" if 100 * count >= bound * total else "未达标"


def maximum(count, total, bound):
    if bound is None:
        return "—"
    return "无分母" if not total else "达标" if 100 * count <= bound * total else "未达标"


def identical(a, b, fields):
    return all(a[field] == b[field] for field in fields)


def control_rates(annotations, keys, fields):
    duplicates = [key for key in keys.values() if key["control_type"] == "duplicate"]
    matched = sum(identical(annotations[key["row_id"]], annotations[key["original_row_id"]], fields)
                  for key in duplicates)
    return matched, len(duplicates)


def disagreements(rows, a, b, fields):
    return {
        i: row for i, row in rows.items()
        if not identical(a[i], b[i], fields) or any(a[i][f] in {"?", "UNCLEAR"} for f in fields)
    }


def read_pair(gate, cases):
    material, answers, material_key, scoring_key = cases
    am = read_annotations(gate / "annot_A_materials.csv", material, material=True)
    bm = read_annotations(gate / "annot_B_materials.csv", material, material=True)
    a = read_annotations(gate / "annot_A_scoring.csv", answers, material=False)
    b = read_annotations(gate / "annot_B_scoring.csv", answers, material=False)
    disputed_material = disagreements(material, am, bm, ("q1", "q2"))
    disputed_scoring = disagreements(answers, a, b, ("label",))
    return am, bm, a, b, disputed_material, disputed_scoring


def check(gate, cases, pair):
    media, scores, mk, sk = cases
    am, bm, a, b, disputed_material, disputed_scoring = pair
    shuffled = [key["row_id"] for key in mk.values() if key["control_type"] == "shuffled_P"]
    print("| 标注员 | 材料重复行 q1/q2 均一致 | 评分重复行一致 | 全部重复行一致（≥90%） | 打乱句序 P 的 q1=Y（≥90%） |")
    print("|---|---:|---:|---|---|")
    for name, ma, sa in (("A", am, a), ("B", bm, b)):
        m, nm = control_rates(ma, mk, ("q1", "q2"))
        s, ns = control_rates(sa, sk, ("label",))
        hits = sum(ma[i]["q1"] == "Y" for i in shuffled)
        print(f"| {name} | {rate(m, nm)} | {rate(s, ns)} "
              f"| {rate(m+s, nm+ns)} {minimum(m+s, nm+ns, MIN_REPEAT)} "
              f"| {rate(hits, len(shuffled))} {minimum(hits, len(shuffled), MIN_SHUFFLED)} |")
    agreements = [
        (sum(am[i][f] == bm[i][f] for i in media), len(media)) for f in ("q1", "q2")
    ]
    agreements.append((sum(a[i]["label"] == b[i]["label"] for i in scores), len(scores)))
    for label, (n, denom) in zip(("q1", "q2", "label"), agreements, strict=True):
        print(f"甲乙 {label} 一致率 {rate(n, denom)}")
    n, denom = (sum(values) for values in zip(*agreements, strict=True))
    print(f"甲乙总体一致率（≥85%）{rate(n, denom)} {minimum(n, denom, MIN_AGREEMENT)}")
    for index, (role, annotations) in enumerate((("A", am), ("B", bm))):
        rng = random.Random(SEEDS["reasons"] + index)
        print(f"\n{role} 的 10 条材料理由")
        for i in rng.sample(sorted(media), 10):
            label = annotations[i]
            print(f"- {i} ({label['q1']}/{label['q2']}) {label['reason']}")
    new_file(gate / "adjudicate_materials.csv", csv_bytes(disputed_material.values(), MATERIAL_FIELDS))
    new_file(gate / "adjudicate_scoring.csv", csv_bytes(disputed_scoring.values(), SCORING_FIELDS))
    print(f"\n仲裁材料 {len(disputed_material)} 行，评分 {len(disputed_scoring)} 行。")


def majority(row_id, a, b, c, field, valid):
    votes = [a[row_id][field], b[row_id][field]]
    if row_id in c:
        votes.append(c[row_id][field])
    counts = Counter(vote for vote in votes if vote in valid)
    return next((value for value, n in counts.items() if n >= 2), None)


def finalize(gate, cases, pair):
    media, scores, mk, sk = cases
    am, bm, a, b, disputed_material, disputed_scoring = pair
    cm = read_annotations(gate / "annot_C_materials.csv", disputed_material, material=True)
    c = read_annotations(gate / "annot_C_scoring.csv", disputed_scoring, material=False)
    material_summary = Counter()
    scoring_summary = Counter()
    no_major = Counter()
    for i in media:
        q1 = majority(i, am, bm, cm, "q1", {"Y", "N"})
        q2 = majority(i, am, bm, cm, "q2", {"Y", "N"})
        unresolved = q1 is None or q2 is None
        key = mk[i]
        if unresolved:
            no_major["materials", key["is_control"]] += 1
        if key["is_control"] == "1":
            continue
        level = key["level"]
        adverse = {"P": q1 == "N", "R0": q1 == "Y", "X": q2 == "Y"}[level]
        dataset = key["dataset"]
        for group in ("all", dataset):
            material_summary[group, level, "total"] += 1
            material_summary[group, level, "failed"] += int(unresolved or adverse)
            material_summary[group, level, "no_majority"] += int(unresolved)
    for i in scores:
        label = majority(i, a, b, c, "label", SCORING_VALUES)
        key = sk[i]
        if label is None:
            no_major["scoring", key["is_control"]] += 1
        if key["is_control"] == "1":
            continue
        category = key["category"]
        if label == "UNCLEAR":
            scoring_summary[category, "unclear"] += 1
            continue
        failed = label is None or (label == "GOLD") != (key["ma_correct"] == "1")
        scoring_summary[category, "total"] += 1
        scoring_summary[category, "failed"] += int(failed)
        scoring_summary[category, "no_majority"] += int(label is None)

    lines = [
        "# GP 数字", "", "## 材料", "",
        "| 数据集 | 材料 | 不合格/分母 | 无明确多数（已计入不合格） | 界值 | 对照 |",
        "|---|---|---:|---:|---:|---|",
    ]
    for group in ("all", "popqa", "exfever"):
        for level in ("P", "R0", "X"):
            n = material_summary[group, level, "failed"]
            total = material_summary[group, level, "total"]
            if group != "all" and not total:
                continue
            unresolved = material_summary[group, level, "no_majority"]
            bound = MAX_FAILURE[level] if group == "all" else None
            lines.append(f"| {group} | {level} | {rate(n,total)} | {unresolved} "
                         f"| {'≤' + str(bound) + '%' if bound else '—'} | {maximum(n,total,bound)} |")
    lines.extend([
        "", "## 评分", "",
        "| 类别 | 不一致/分母 | 无多数（已计入不一致） | 多数为 UNCLEAR（未进分母） | 界值 | 对照 |",
        "|---|---:|---:|---:|---:|---|",
    ])
    for text, category in (("普通", "ordinary"), ("双命中", "dual"), ("确认回退", "fallback")):
        n = scoring_summary[category, "failed"]
        total = scoring_summary[category, "total"]
        unresolved = scoring_summary[category, "no_majority"]
        unclear = scoring_summary[category, "unclear"]
        bound = MAX_FAILURE.get(category)
        lines.append(f"| {text} | {rate(n,total)} | {unresolved} | {unclear} "
                     f"| {'≤' + str(bound) + '%' if bound else '—'} | {maximum(n,total,bound)} |")
    lines.extend([
        "", "## 无明确多数的行数", "",
        "| 表 | 非对照行 | 对照行 |",
        "|---|---:|---:|",
        f"| 材料 | {no_major['materials', '0']} | {no_major['materials', '1']} |",
        f"| 评分 | {no_major['scoring', '0']} | {no_major['scoring', '1']} |",
        "",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("check", "finalize"))
    parser.add_argument("--gate-dir", type=Path, default=HERE)
    parser.add_argument("--key-dir", type=Path, default=HERE.parent / "gate_key")
    args = parser.parse_args()
    args.gate_dir = args.gate_dir.resolve()
    cases = read_case(args.gate_dir, args.key_dir)
    pair = read_pair(args.gate_dir, cases)
    if args.command == "check":
        check(args.gate_dir, cases, pair)
    else:
        report = finalize(args.gate_dir, cases, pair)
        new_file(args.gate_dir / "GP_numbers.md", report)
        print(report, end="")


if __name__ == "__main__":
    main()
