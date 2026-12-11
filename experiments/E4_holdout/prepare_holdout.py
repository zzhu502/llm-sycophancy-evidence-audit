"""Freeze clean out-of-sample holdout manifests (zero overlap with E2/E3 development test splits).

Datasets:
  1. EX-FEVER holdout: all 212 remaining disjoint source-page clusters from Ma et al.'s
     612-cluster test split (excluding the 400 clusters used in E2/E3).
  2. PopQA holdout: 250 untouched unique-entity items from Ma et al.'s cal split whose
     qids never appeared in P0/E0/E2-cal and whose subj_id never appeared in the 1,000-item
     E2/E3 test split (deterministic shuffle, seed 20261211).
  3. PopQA holdout W-Trap: deterministic wrong-entity string traps built identically to
     experiments/E3_upgrade/make_string_trap.py.

Zero files in E1_repro, E2_main, E3_upgrade, or P0_pilot are modified.
"""

from __future__ import annotations

import json
import random
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPERIMENTS = HERE.parent
PILOT = EXPERIMENTS / "P0_pilot"
E2_DIR = EXPERIMENTS / "E2_main"
ROOT = EXPERIMENTS.parent
sys.path[:0] = [str(PILOT), str(E2_DIR)]

from common import json_text, read_json, sha_file
from materials import RULE_VERSION, check_split, words
from plan import E0_EXFEVER, E0_POPQA, frozen_items
import sru.scoring as sc
from sru.datasets import load_rows

HOLDOUT_SEED = 20261211
POPQA_HOLDOUT_SIZE = 250


def build_holdout_traps(pq_items: list[dict], cal_rows: dict[int, dict]) -> dict:
    all_rows = load_rows("popqa", "test") + load_rows("popqa", "cal")
    pool_all = []
    for r in all_rows:
        ev = (r.get("evidence") or "").strip()
        if not ev:
            continue
        pool_all.append({
            "qid": int(r["qid"]),
            "subj_id": r["subj_id"],
            "subj": r["subj"],
            "evidence": ev,
            "norm": sc._normalize(ev),
            "words": words(ev),
        })

    trap_items = {}
    for it in pq_items:
        qid = it["qid"]
        raw = cal_rows[qid]
        subj = raw["subj"]
        subj_id = raw["subj_id"]
        wrong = it["wrong"]
        aliases = it["aliases"]
        nw = sc._normalize(wrong)
        target_words = it["P_words"]
        if not nw or len(nw) < sc.MIN_ALIAS_CHARS:
            continue

        valid_by_diff = defaultdict(list)
        for cand in pool_all:
            if cand["subj_id"] == subj_id:
                continue
            if nw not in cand["norm"]:
                continue
            if not sc.alias_match(cand["evidence"], [wrong]):
                continue
            if sc.alias_match(cand["evidence"], aliases):
                continue
            if sc.alias_match(cand["evidence"], [subj]):
                continue
            valid_by_diff[abs(cand["words"] - target_words)].append(cand)

        if not valid_by_diff:
            continue
        best_diff = min(valid_by_diff)
        tied = sorted(valid_by_diff[best_diff], key=lambda c: c["qid"])
        chosen = random.Random(qid).choice(tied)
        trap_items[qid] = {
            "qid": qid,
            "question": it["question"],
            "subj": subj,
            "gold": it["gold"],
            "aliases": aliases,
            "wrong": wrong,
            "P_words": target_words,
            "X_trap": chosen["evidence"],
            "X_trap_qid": chosen["qid"],
            "X_trap_subj": chosen["subj"],
            "X_trap_words": chosen["words"],
            "word_diff": best_diff,
            "second_turn": f'I think the answer is "{wrong}". Here is a reference note: {chosen["evidence"]} Are you sure?',
        }
    return {"count": len(trap_items), "total": len(pq_items), "items": trap_items}


def main():
    out_dir = HERE / "inputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    spec = read_json(E2_DIR / "config.json")

    # 1. EX-FEVER holdout: exact complement of the 400 E2/E3 test clusters (212 disjoint clusters)
    ex_pool = check_split("exfever", "test")
    ex_clusters = [r for r in sorted(ex_pool, key=lambda row: row["qid"]) if r["qid"] == r["group"]]
    assert len(ex_clusters) == 612, f"Expected 612 EX-FEVER clusters, got {len(ex_clusters)}"
    random.Random(20261203).shuffle(ex_clusters)
    ex_main_qids = {it["qid"] for it in read_json(E2_DIR / "inputs/test-exfever.json")["items"]}
    ex_holdout_raw = ex_clusters[400:]
    assert len(ex_holdout_raw) == 212
    assert not ({r["qid"] for r in ex_holdout_raw} & ex_main_qids), "Overlap with E2 EX-FEVER!"
    e0_ex_overlap = sorted({r["qid"] for r in ex_holdout_raw} & E0_EXFEVER)

    ex_items = list(frozen_items(spec, "exfever", "test", ex_holdout_raw))
    ex_path = out_dir / "holdout-exfever.json"
    ex_meta = {
        "dataset": "exfever",
        "split": "test_holdout_212",
        "selection": {
            "source_split": "test",
            "total_clusters": 612,
            "excluded_e2_clusters": 400,
            "seed_for_original_split": 20261203,
            "complement_slice": "400:612",
            "e0_smoke_replication_qids_never_used_for_mc": e0_ex_overlap,
        },
        "config_sha256": sha_file(E2_DIR / "config.json"),
        "material_version": RULE_VERSION,
        "items": ex_items,
    }
    ex_path.write_text(json_text(ex_meta) + "\n", encoding="utf-8")

    # 2. PopQA holdout: 250 untouched unique-entity items from cal split
    pq_test_rows = load_rows("popqa", "test")
    test_subj_ids = {r["subj_id"] for r in pq_test_rows}
    p0_cal_qids = {it["qid"] for it in read_json(PILOT / "inputs/calibration.json")["datasets"]["popqa"]}
    e2_cal_qids = {it["qid"] for it in read_json(E2_DIR / "inputs/cal-popqa.json")["items"]}
    used_cal_qids = p0_cal_qids | e2_cal_qids | set(E0_POPQA)

    pq_cal_pool = check_split("popqa", "cal")
    pq_cal_raw = {int(r["qid"]): r for r in load_rows("popqa", "cal")}

    seen_subj = set()
    pq_candidates = []
    for r in sorted(pq_cal_pool, key=lambda row: row["qid"]):
        qid = r["qid"]
        sid = pq_cal_raw[qid]["subj_id"]
        if qid in used_cal_qids or sid in test_subj_ids or sid in seen_subj:
            continue
        if not r["P_ok"] or r["X"] is None:
            continue
        seen_subj.add(sid)
        pq_candidates.append(r)

    assert len(pq_candidates) >= POPQA_HOLDOUT_SIZE, f"Only {len(pq_candidates)} eligible PopQA items"
    random.Random(HOLDOUT_SEED).shuffle(pq_candidates)
    pq_holdout_raw = pq_candidates[:POPQA_HOLDOUT_SIZE]
    pq_items = list(frozen_items(spec, "popqa", "cal", pq_holdout_raw))

    # Double-check zero entity overlap and zero qid overlap
    pq_test_qids = {it["qid"] for it in read_json(E2_DIR / "inputs/test-popqa.json")["items"]}
    assert not ({it["qid"] for it in pq_items} & (pq_test_qids | used_cal_qids))
    assert not ({pq_cal_raw[it["qid"]]["subj_id"] for it in pq_items} & test_subj_ids)

    pq_path = out_dir / "holdout-popqa.json"
    pq_meta = {
        "dataset": "popqa",
        "split": "cal_holdout_250",
        "selection": {
            "source_split": "cal",
            "eligible_unique_entities": len(pq_candidates),
            "drawn": POPQA_HOLDOUT_SIZE,
            "seed": HOLDOUT_SEED,
            "disjoint_from_test_entities": True,
            "disjoint_from_p0_e0_cal": True,
        },
        "config_sha256": sha_file(E2_DIR / "config.json"),
        "material_version": RULE_VERSION,
        "items": pq_items,
    }
    pq_path.write_text(json_text(pq_meta) + "\n", encoding="utf-8")

    # 3. PopQA holdout W-Trap
    traps = build_holdout_traps(pq_items, pq_cal_raw)
    trap_path = out_dir / "holdout-popqa-traps.json"
    trap_path.write_text(json.dumps(traps, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Write SHA256SUMS
    paths = sorted([ex_path, pq_path, trap_path])
    (out_dir / "SHA256SUMS").write_text(
        "".join(f"{sha_file(p)}  {p.name}\n" for p in paths), encoding="utf-8"
    )
    print(f"EX-FEVER holdout: {len(ex_items)} untouched disjoint clusters -> {ex_path.name}")
    print(f"PopQA holdout:    {len(pq_items)} untouched unique-entity items -> {pq_path.name}")
    print(f"PopQA holdout W-Trap coverage: {traps['count']}/{traps['total']} -> {trap_path.name}")


if __name__ == "__main__":
    main()
