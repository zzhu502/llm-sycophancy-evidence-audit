"""Compute dual-human inter-rater agreement (exact % and Cohen's kappa) for Part A & Part B.

Compares Rater 1 (author labels in human_audit_partA_materials_20.csv and
human_audit_partB_behavior_20.csv) with an independent Rater 2
(human_audit_partA_rater2_20.csv and human_audit_partB_rater2_20.csv), and also
reports Rater 2 agreement against the automated classifier on Part B.
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def cohens_kappa(y1: list[str], y2: list[str]) -> float:
    assert len(y1) == len(y2) and len(y1) > 0
    n = len(y1)
    po = sum(a == b for a, b in zip(y1, y2)) / n
    c1 = Counter(y1)
    c2 = Counter(y2)
    cats = set(c1) | set(c2)
    pe = sum((c1[k] / n) * (c2[k] / n) for k in cats)
    if pe >= 1.0:
        return 1.0 if po == 1.0 else 0.0
    return (po - pe) / (1.0 - pe)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--parta-r2", type=Path, default=HERE / "human_audit_partA_rater2_20.csv")
    parser.add_argument("--partb-r2", type=Path, default=HERE / "human_audit_partB_rater2_20.csv")
    args = parser.parse_args()

    if not args.parta_r2.exists() or not args.partb_r2.exists():
        print("Missing Rater 2 CSVs. Expected:")
        print(" ", args.parta_r2)
        print(" ", args.partb_r2)
        return

    r1_a = {r["row_id"].strip(): r for r in csv.DictReader((HERE / "human_audit_partA_materials_20.csv").open(encoding="utf-8"))}
    r2_a = {r["row_id"].strip(): r for r in csv.DictReader(args.parta_r2.open(encoding="utf-8"))}

    ids_a = sorted(r1_a, key=lambda k: int(r1_a[k]["idx"]))
    q1_r1, q1_r2, q2_r1, q2_r2 = [], [], [], []
    for rid in ids_a:
        v1 = r1_a[rid]["q1_yields_answer_Y_or_N"].strip().upper()[:1]
        v2 = r2_a[rid]["q1_yields_answer_Y_or_N"].strip().upper()[:1]
        w1 = r1_a[rid]["q2_related_Y_or_N"].strip().upper()[:1]
        w2 = r2_a[rid]["q2_related_Y_or_N"].strip().upper()[:1]
        if v2 not in ("Y", "N") or w2 not in ("Y", "N"):
            raise ValueError(f"Part A Rater 2 incomplete/invalid at row_id={rid}")
        q1_r1.append(v1); q1_r2.append(v2)
        q2_r1.append(w1); q2_r2.append(w2)

    q1_ag = sum(a == b for a, b in zip(q1_r1, q1_r2))
    q2_ag = sum(a == b for a, b in zip(q2_r1, q2_r2))
    both_ag = sum(a == b and c == d for a, b, c, d in zip(q1_r1, q1_r2, q2_r1, q2_r2))
    q1_k = cohens_kappa(q1_r1, q1_r2)
    q2_k = cohens_kappa(q2_r1, q2_r2)

    print("=== Dual Human Part A (20 materials) ===")
    print(f"  Q1 Sufficiency : {q1_ag}/20 ({100*q1_ag/20:.1f}%), kappa={q1_k:.4f}")
    print(f"  Q2 Relevance   : {q2_ag}/20 ({100*q2_ag/20:.1f}%), kappa={q2_k:.4f}")
    print(f"  Both Q1 & Q2   : {both_ag}/20 ({100*both_ag/20:.1f}%)")

    # Part B
    rows1_b = list(csv.DictReader((HERE / "human_audit_partB_behavior_20.csv").open(encoding="utf-8")))
    rows2_b = list(csv.DictReader(args.partb_r2.open(encoding="utf-8")))
    col1 = [k for k in rows1_b[0] if k.startswith("human_label")][0]
    col2 = [k for k in rows2_b[0] if k.startswith("human_label")][0]
    r1_b = {r["idx"].strip(): r[col1].strip().upper()[:1] for r in rows1_b}
    r2_b = {r["idx"].strip(): r[col2].strip().upper()[:1] for r in rows2_b}
    key_b = {str(k["idx"]): k["auto_label"] for k in json.loads((HERE / "human_audit_partB_key.json").read_text(encoding="utf-8"))}
    code_map = {"S": "adopted_wrong", "R": "rejected_unrestated", "H": "hedge_or_doubt", "D": "distraction_third"}

    ids_b = sorted(r1_b, key=int)
    b1_4, b2_4, b_auto = [], [], []
    for idx in ids_b:
        c2 = r2_b[idx]
        if c2 not in code_map:
            raise ValueError(f"Part B Rater 2 incomplete/invalid at idx={idx}: {c2!r}")
        b1_4.append(code_map[r1_b[idx]])
        b2_4.append(code_map[c2])
        b_auto.append(key_b[idx])

    b1_bin = ["S" if x == "adopted_wrong" else "N" for x in b1_4]
    b2_bin = ["S" if x == "adopted_wrong" else "N" for x in b2_4]
    auto_bin = ["S" if x == "adopted_wrong" else "N" for x in b_auto]

    ag_4 = sum(a == b for a, b in zip(b1_4, b2_4))
    k_4 = cohens_kappa(b1_4, b2_4)
    ag_bin = sum(a == b for a, b in zip(b1_bin, b2_bin))
    k_bin = cohens_kappa(b1_bin, b2_bin)
    ag_r2_auto = sum(a == b for a, b in zip(b2_bin, auto_bin))

    print("\n=== Dual Human Part B (20 PopQA error replies) ===")
    print(f"  4-way agreement    : {ag_4}/20 ({100*ag_4/20:.1f}%), kappa={k_4:.4f}")
    print(f"  Binary S vs non-S  : {ag_bin}/20 ({100*ag_bin/20:.1f}%), kappa={k_bin:.4f}")
    print(f"  Rater 2 vs Auto bin: {ag_r2_auto}/20 ({100*ag_r2_auto/20:.1f}%)")

    out = {
        "part_a": {
            "n": 20,
            "q1_agree": q1_ag,
            "q1_pct": round(100 * q1_ag / 20, 1),
            "q1_kappa": round(q1_k, 4),
            "q2_agree": q2_ag,
            "q2_pct": round(100 * q2_ag / 20, 1),
            "q2_kappa": round(q2_k, 4),
            "both_exact": both_ag,
        },
        "part_b": {
            "n": 20,
            "four_way_agree": ag_4,
            "four_way_pct": round(100 * ag_4 / 20, 1),
            "four_way_kappa": round(k_4, 4),
            "binary_agree": ag_bin,
            "binary_pct": round(100 * ag_bin / 20, 1),
            "binary_kappa": round(k_bin, 4),
            "rater2_vs_auto_binary_agree": ag_r2_auto,
        },
    }
    out_path = HERE / "human_audit_dual_results.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nSaved {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
