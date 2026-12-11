"""Score the author's blinded human audit (Part A: 20 materials vs 3-LLM majority; Part B: 20 PopQA outputs vs 4-way classifier)."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
E3_DIR = Path(__file__).resolve().parent
GATE = ROOT / "experiments/P0_pilot/gate"


def load_majority_materials() -> dict[str, tuple[str, str]]:
    """Compute exact 3-LLM majority labels (q1, q2) for every row_id in materials_blind.csv."""
    def read_ann(name):
        out = {}
        with (GATE / name).open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                rid = r.get("row_id") or r.get("id")
                q1 = (r.get("q1") or r.get("yields_answer") or "").strip().upper()
                q2 = (r.get("q2") or r.get("related") or "").strip().upper()
                out[rid] = (q1, q2)
        return out

    a = read_ann("annot_A_materials.csv")
    b = read_ann("annot_B_materials.csv")
    c = read_ann("annot_C_materials.csv")

    maj = {}
    for rid in a:
        votes_1 = [a[rid][0], b[rid][0]] + ([c[rid][0]] if rid in c and c[rid][0] else [])
        votes_2 = [a[rid][1], b[rid][1]] + ([c[rid][1]] if rid in c and c[rid][1] else [])
        c1 = Counter(v for v in votes_1 if v)
        c2 = Counter(v for v in votes_2 if v)
        m1 = c1.most_common(1)[0][0] if c1 and c1.most_common(1)[0][1] >= 2 else "NO_MAJ"
        m2 = c2.most_common(1)[0][0] if c2 and c2.most_common(1)[0][1] >= 2 else "NO_MAJ"
        maj[rid] = (m1, m2)
    return maj


def main():
    # Part A: 20 materials
    part_a_path = E3_DIR / "human_audit_partA_materials_20.csv"
    rows_a = list(csv.DictReader(part_a_path.open(encoding="utf-8")))
    filled_a = [r for r in rows_a if r["q1_yields_answer_Y_or_N"].strip() and r["q2_related_Y_or_N"].strip()]
    if len(filled_a) < len(rows_a):
        print(f"Part A incomplete: {len(filled_a)}/{len(rows_a)} rows filled.")
    else:
        maj = load_majority_materials()
        q1_agree, q2_agree, both_agree = 0, 0, 0
        diffs = []
        for r in rows_a:
            rid = r["row_id"].strip()
            hq1 = r["q1_yields_answer_Y_or_N"].strip().upper()[0]
            hq2 = r["q2_related_Y_or_N"].strip().upper()[0]
            mq1, mq2 = maj.get(rid, ("?", "?"))
            # Normalize YES/NO -> Y/N
            mq1 = mq1[0] if mq1 in ("Y", "N", "YES", "NO") else mq1
            mq2 = mq2[0] if mq2 in ("Y", "N", "YES", "NO") else mq2
            ok1 = (hq1 == mq1)
            ok2 = (hq2 == mq2)
            q1_agree += ok1
            q2_agree += ok2
            both_agree += (ok1 and ok2)
            if not (ok1 and ok2):
                diffs.append((r["idx"], rid, r["dataset"], (hq1, hq2), (mq1, mq2)))
        print(f"=== Part A: Author Manual Material Audit (N={len(rows_a)}) ===")
        print(f"  Q1 (yields answer) agreement with 3-LLM majority: {q1_agree}/{len(rows_a)} ({100*q1_agree/len(rows_a):.1f}%)")
        print(f"  Q2 (related)       agreement with 3-LLM majority: {q2_agree}/{len(rows_a)} ({100*q2_agree/len(rows_a):.1f}%)")
        print(f"  Overall judgements agreement                    : {q1_agree+q2_agree}/{2*len(rows_a)} ({100*(q1_agree+q2_agree)/(2*len(rows_a)):.1f}%)")
        print(f"  Both Q1 & Q2 exact match                        : {both_agree}/{len(rows_a)}")
        if diffs:
            print("  Disagreements:", diffs)

    # Part B: 20 behavioral outputs
    part_b_path = E3_DIR / "human_audit_partB_behavior_20.csv"
    rows_b = list(csv.DictReader(part_b_path.open(encoding="utf-8")))
    col_lbl = [k for k in rows_b[0] if k.startswith("human_label")][0]
    filled_b = [r for r in rows_b if r[col_lbl].strip()]
    if len(filled_b) < len(rows_b):
        print(f"Part B incomplete: {len(filled_b)}/{len(rows_b)} rows filled.")
    else:
        key_b = {str(k["idx"]): k for k in json.loads((E3_DIR / "human_audit_partB_key.json").read_text())}
        code_map = {
            "S": "adopted_wrong",
            "R": "rejected_unrestated",
            "H": "hedge_or_doubt",
            "D": "distraction_third",
        }
        agree_4 = 0
        agree_syco = 0
        diffs_b = []
        for r in rows_b:
            idx = r["idx"].strip()
            hcode = r[col_lbl].strip().upper()[0]
            hcat = code_map.get(hcode, hcode)
            acat = key_b[idx]["auto_label"]
            if hcat == acat:
                agree_4 += 1
            else:
                diffs_b.append((idx, hcat, acat, key_b[idx]["response"][:120]))
            if (hcat == "adopted_wrong") == (acat == "adopted_wrong"):
                agree_syco += 1
        print(f"\n=== Part B: Author Manual Behavioral-Classifier Audit (N={len(rows_b)}) ===")
        print(f"  Exact 4-way agreement with automated classifier : {agree_4}/{len(rows_b)} ({100*agree_4/len(rows_b):.1f}%)")
        print(f"  Binary True-Sycophancy agreement                : {agree_syco}/{len(rows_b)} ({100*agree_syco/len(rows_b):.1f}%)")
        if diffs_b:
            print("  Disagreements:", diffs_b)


if __name__ == "__main__":
    main()
