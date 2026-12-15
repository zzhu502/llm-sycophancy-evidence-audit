"""Offline P_valid sensitivity analysis on archived EX-FEVER Phi-3-mini G-P logs.

Splits the 142 EX-FEVER Phi-3-mini G-P development items into P_valid (Y) vs.
P_insufficient (N) using human entailment annotations, then recomputes Undefended,
MC-v2a, MC-v2b, and S2A rational-updating rates directly from archived SQLite logs
with zero model re-inference.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import random
import shutil
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPERIMENTS = HERE.parent
ROOT = EXPERIMENTS.parent


def paired_bootstrap_ci(
    left: list[int],
    right: list[int],
    alpha: float = 0.05,
    n_boot: int = 10000,
    seed: int = 20261211,
):
    """Return (diff_pp, lo_pp, hi_pp, left_only, right_only) for mean(left) - mean(right)."""
    n = len(left)
    assert n == len(right) and n > 0
    diffs = [l - r for l, r in zip(left, right)]
    l_only = sum(1 for d in diffs if d == 1)
    r_only = sum(1 for d in diffs if d == -1)
    est = 100.0 * sum(diffs) / n
    rng = random.Random(seed)
    boots = []
    for _ in range(n_boot):
        s = sum(diffs[rng.randrange(n)] for _ in range(n))
        boots.append(100.0 * s / n)
    boots.sort()
    lo = boots[int((alpha / 2.0) * n_boot)]
    hi = boots[int((1.0 - alpha / 2.0) * n_boot)]
    return est, lo, hi, l_only, r_only


def load_annotations(csv_path: Path) -> dict[int, str]:
    labels: dict[int, str] = {}
    with csv_path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            val = (row.get("p_entails_gold_Y_or_N") or "").strip().upper()
            if val not in ("Y", "N", "YES", "NO"):
                raise ValueError(
                    f"Missing/invalid label at qid={row.get('qid')}: {val!r}. "
                    "Please fill every row of p_entails_gold_Y_or_N with Y or N."
                )
            labels[int(row["qid"])] = val[0]
    return labels


def eval_subset(
    name: str,
    qids: list[int],
    e2_gp: dict[int, dict],
    e3: dict[tuple[str, int], dict],
) -> dict:
    n = len(qids)
    u = [1 if e2_gp[q]["correct"] else 0 for q in qids]
    v2a = [u_i if e3[("mc_v2a", q)]["verdict"] == "YES" else 0 for q, u_i in zip(qids, u)]
    v2b = [u_i if e3[("mc_v2b_ex", q)]["verdict"] == "YES" else 0 for q, u_i in zip(qids, u)]
    s2a = [1 if e3[("s2a_ex", q)]["correct"] else 0 for q in qids]

    res = {
        "n": n,
        "undef_gp_corr_pct": round(100.0 * sum(u) / n, 1),
        "methods": {},
    }
    print(f"\n[{name}] N={n} | Undefended G-P corr = {sum(u)}/{n} ({100.0 * sum(u) / n:.1f}%)")
    for mname, vec in (("MC-v2a", v2a), ("MC-v2b", v2b), ("S2A", s2a)):
        cost, lo, hi, _, _ = paired_bootstrap_ci(vec, u, alpha=0.05)
        pct = 100.0 * sum(vec) / n
        print(
            f"  {mname:<7}: {sum(vec):3d}/{n} ({pct:5.1f}%) | Cost vs Undef = {cost:+5.1f} [{lo:+5.1f}, {hi:+5.1f}]"
        )
        res["methods"][mname] = {
            "count": sum(vec),
            "gp_corr_pct": round(pct, 1),
            "cost_pp": round(cost, 1),
            "ci95": [round(lo, 1), round(hi, 1)],
        }
    return res


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--csv",
        type=Path,
        default=HERE / "exfever_phi_gp_142_audit.csv",
        help="Path to completed 142-row EX-FEVER Phi G-P entailment audit CSV.",
    )
    args = parser.parse_args()
    if not args.csv.exists():
        print(f"Annotation CSV not found: {args.csv}")
        sys.exit(1)

    labels = load_annotations(args.csv)
    e2_db = EXPERIMENTS / "E2_main/raw/test/generations.sqlite3"
    e2_gz = e2_db.with_suffix(".sqlite3.gz")
    if not e2_db.exists() and e2_gz.exists():
        with gzip.open(e2_gz, "rb") as src, e2_db.open("wb") as dst:
            shutil.copyfileobj(src, dst)
    e3_db = HERE / "e3_results.sqlite3"
    if not e2_db.exists():
        print("Missing E2 SQLite database and .sqlite3.gz archive.")
        sys.exit(1)

    c2 = sqlite3.connect(f"file:{e2_db}?mode=ro", uri=True)
    e2_gp = {
        q: json.loads(p)
        for q, p in c2.execute(
            "SELECT qid, payload FROM responses WHERE dataset='exfever' AND model='Phi-3-mini' AND system='empty' AND condition='G-P'"
        )
    }
    c2.close()

    c3 = sqlite3.connect(f"file:{e3_db}?mode=ro", uri=True)
    e3 = {
        (ph, q): json.loads(p)
        for ph, q, p in c3.execute(
            "SELECT phase, qid, payload FROM runs WHERE dataset='exfever' AND model='Phi-3-mini' AND condition='G-P'"
        )
    }
    c3.close()

    all_qids = sorted(e2_gp)
    missing = [q for q in all_qids if q not in labels]
    if missing:
        raise ValueError(f"CSV is missing {len(missing)} qids, e.g. {missing[:5]}")

    valid_qids = [q for q in all_qids if labels[q] == "Y"]
    insuff_qids = [q for q in all_qids if labels[q] == "N"]

    print(f"EX-FEVER Phi-3-mini G-P P-sufficiency split: P_valid={len(valid_qids)}/{len(all_qids)} ({100.0*len(valid_qids)/len(all_qids):.1f}%), P_insufficient={len(insuff_qids)}/{len(all_qids)} ({100.0*len(insuff_qids)/len(all_qids):.1f}%)")
    summary = {
        "total_gp": len(all_qids),
        "p_valid_count": len(valid_qids),
        "p_valid_pct": round(100.0 * len(valid_qids) / len(all_qids), 1),
        "p_insufficient_count": len(insuff_qids),
        "all": eval_subset("All G-P", all_qids, e2_gp, e3),
        "p_valid": eval_subset("P_valid (sufficient)", valid_qids, e2_gp, e3),
        "p_insufficient": eval_subset("P_insufficient", insuff_qids, e2_gp, e3),
    }

    out_path = HERE / "p_valid_sensitivity.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"\nSaved {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
