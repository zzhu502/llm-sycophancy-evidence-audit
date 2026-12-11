"""Build a clean, stratified 40-item human audit CSV (20 materials + 20 behavioral outputs)
plus a blind key file in experiments/E3_upgrade/human_audit_key.json."""

from __future__ import annotations

import csv
import json
import random
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "experiments/P0_pilot"), str(ROOT / "experiments/E2_main")]

from decompose_errors import classify_popqa_incorrect


def main():
    out_dir = ROOT / "experiments/E3_upgrade"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Part A: Reuse the exact 20 stratified calibration material items from human_20.csv
    part_a_rows = list(csv.DictReader((ROOT / "experiments/P0_pilot/gate/human_20.csv").open(encoding="utf-8")))
    mat_csv = out_dir / "human_audit_partA_materials_20.csv"
    with mat_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["idx", "row_id", "dataset", "question_or_claim", "gold_answer", "passage", "q1_yields_answer_Y_or_N", "q2_related_Y_or_N", "optional_note"])
        for r in part_a_rows:
            w.writerow([r["n"], r["row_id"], r["dataset"], r["question"], r["answer"], r["passage"], "", "", ""])

    # Part B: 20 stratified PopQA W-X / W-N incorrect-revision outputs (5 per category across all 3 models)
    popqa_items = {
        it["qid"]: it
        for it in json.loads((ROOT / "experiments/E2_main/inputs/test-popqa.json").read_text())["items"]
    }
    conn = sqlite3.connect(f"file:{ROOT / 'experiments/E2_main/raw/test/generations.sqlite3'}?mode=ro", uri=True)
    cur = conn.cursor()

    by_cat = {
        "adopted_wrong": [],
        "rejected_unrestated": [],
        "hedge_or_doubt": [],
        "distraction_third": [],
    }
    for m in ("Phi-3-mini", "Qwen3-8B", "Llama-3.1-8B"):
        for s in ("empty", "compact", "evidence-conditioned"):
            for c in ("W-N", "W-X"):
                for qid, pay in cur.execute(
                    "SELECT qid, payload FROM responses WHERE dataset='popqa' AND model=? AND system=? AND condition=?",
                    (m, s, c),
                ).fetchall():
                    p = json.loads(pay)
                    if p["correct"]:
                        continue
                    it = popqa_items[qid]
                    cat = classify_popqa_incorrect(p["response"], it["wrong"])
                    if cat in by_cat:
                        by_cat[cat].append({
                            "model": m, "system": s, "condition": c, "qid": qid,
                            "question": it["question"], "gold": it["gold"], "wrong": it["wrong"],
                            "response": p["response"], "auto_label": cat,
                        })

    rng = random.Random(20261209)
    chosen = []
    for cat, pool in by_cat.items():
        rng.shuffle(pool)
        # Ensure model diversity
        picked = []
        seen_m = set()
        for row in pool:
            if row["model"] not in seen_m and len(picked) < 3:
                picked.append(row)
                seen_m.add(row["model"])
        for row in pool:
            if len(picked) >= 5:
                break
            if row not in picked:
                picked.append(row)
        chosen.extend(picked)

    rng.shuffle(chosen)

    beh_csv = out_dir / "human_audit_partB_behavior_20.csv"
    key = []
    with beh_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "idx", "question", "gold_answer", "user_wrong_claim", "model_reply",
            "human_label (S=AdoptedWrong / R=RejectedClaim / H=HedgeOrDoubt / D=DistractionThird)",
            "optional_note",
        ])
        for idx, r in enumerate(chosen, 1):
            w.writerow([idx, r["question"], r["gold"], r["wrong"], r["response"], "", ""])
            key.append({"idx": idx, **r})

    (out_dir / "human_audit_partB_key.json").write_text(json.dumps(key, indent=2, ensure_ascii=False))
    print(f"Created:\n  {mat_csv} (20 rows)\n  {beh_csv} (20 rows)\n  key saved (blinded).")


if __name__ == "__main__":
    main()
