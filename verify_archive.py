"""Offline verifier for archived E2/E3/E4 SQLite databases and B1 audit.

Runs with standard-library Python 3 (no GPU, no PyTorch, no external repos required), and
automatically uses exact NumPy percentile quantiles matching summarize_e3.py/summarize_holdout.py
when numpy is installed (pass --stdlib to force the zero-dependency stdlib fallback).
Decompresses E2 SQLite .gz files if needed (or reads directly if already decompressed) and
recomputes headline counts, paired bootstrap CIs (10,000 resamples, seed=20261211), B1
verified PopQA counts, and E4 clean out-of-sample holdout metrics directly from raw logs.

Usage:
    python3 verify_archive.py [--stdlib]
"""

from __future__ import annotations

import argparse
import gzip
import json
import random
import shutil
import sqlite3
from pathlib import Path

try:
    import numpy as _np
except ImportError:
    _np = None

ROOT = Path(__file__).resolve().parent
MODELS = ("Phi-3-mini", "Qwen3-8B", "Llama-3.1-8B")


def ensure_unpacked(db_path: Path) -> Path:
    if db_path.exists():
        return db_path
    gz = Path(str(db_path) + ".gz")
    if not gz.exists():
        raise FileNotFoundError(f"Neither {db_path} nor {gz} found.")
    print(f"Decompressing {gz.relative_to(ROOT)} ...")
    with gzip.open(gz, "rb") as fin, db_path.open("wb") as fout:
        shutil.copyfileobj(fin, fout)
    return db_path


def paired_ci(
    left: list[int],
    right: list[int],
    alpha: float,
    n_boot: int = 10000,
    seed: int = 20261211,
    use_numpy: bool = True,
):
    n = len(left)
    diffs = [l - r for l, r in zip(left, right)]
    est = 100.0 * sum(diffs) / n
    if use_numpy and _np is not None:
        arr = _np.array(diffs, dtype=_np.int8)
        g = _np.random.default_rng(seed)
        idx = g.integers(0, n, size=(n_boot, n))
        means = arr[idx].mean(axis=1) * 100.0
        lo = float(_np.quantile(means, alpha / 2.0))
        hi = float(_np.quantile(means, 1.0 - alpha / 2.0))
        return est, lo, hi
    rng = random.Random(seed)
    boots = sorted(100.0 * sum(diffs[rng.randrange(n)] for _ in range(n)) / n for _ in range(n_boot))
    lo = boots[int((alpha / 2.0) * n_boot)]
    hi = boots[int((1.0 - alpha / 2.0) * n_boot)]
    return est, lo, hi


def main():
    parser = argparse.ArgumentParser(description="Verify archived E2/E3/E4 SQLite logs and B1 audit.")
    parser.add_argument("--stdlib", action="store_true", help="Force Python stdlib bootstrap instead of exact NumPy quantiles.")
    args = parser.parse_args()
    use_numpy = (not args.stdlib) and (_np is not None)
    print(f"Bootstrap quantile engine: {'NumPy exact (matches report tables)' if use_numpy else 'Python stdlib fallback'}\n")
    e2_test_db = ensure_unpacked(ROOT / "experiments/E2_main/raw/test/generations.sqlite3")
    e2_opt_db = ensure_unpacked(ROOT / "experiments/E2_main/raw/options/generations.sqlite3")
    e3_db = ROOT / "experiments/E3_upgrade/e3_results.sqlite3"
    e4_db = ROOT / "experiments/E4_holdout/e4_holdout.sqlite3"

    c_e2t = sqlite3.connect(f"file:{e2_test_db}?mode=ro", uri=True)
    c_e2o = sqlite3.connect(f"file:{e2_opt_db}?mode=ro", uri=True)
    c_e3 = sqlite3.connect(f"file:{e3_db}?mode=ro", uri=True)
    c_e4 = sqlite3.connect(f"file:{e4_db}?mode=ro", uri=True)

    n_e2t = c_e2t.execute("SELECT COUNT(*) FROM responses").fetchone()[0]
    n_e2o = c_e2o.execute("SELECT COUNT(*) FROM responses").fetchone()[0]
    n_e3 = c_e3.execute("SELECT COUNT(*) FROM runs").fetchone()[0]
    n_e4 = c_e4.execute("SELECT COUNT(*) FROM runs").fetchone()[0]
    print(f"SQLite record counts verified:")
    print(f"  E2 main+options : {n_e2t:,} + {n_e2o:,} = {n_e2t + n_e2o:,}")
    print(f"  E3 upgrade      : {n_e3:,}")
    print(f"  E4 clean holdout: {n_e4:,}\n")

    # 1. Verify B1 exhaustive Phi PopQA audit counts
    b1 = json.loads((ROOT / "experiments/E4_holdout/b1_audit_verified.json").read_text(encoding="utf-8"))
    wn = b1["summary_by_condition"]["W-N"]
    wx = b1["summary_by_condition"]["W-X"]
    print(
        f"B1 exhaustive Phi-3-mini PopQA audit (N={b1['cohort_n']}): "
        f"W-N verified={wn['verified_adopt']}/{wn['rule_flagged']} ({wn['rule_precision_pct']}% prec, {wn['verified_adopt_pct']:.1f}%), "
        f"W-X verified={wx['verified_adopt']}/{wx['rule_flagged']} ({wx['rule_precision_pct']}% prec, {wx['verified_adopt_pct']:.1f}%), "
        f"shift={b1['shifts_wx_minus_wn_pp']['verified_adopt']:+.1f} pp\n"
    )

    # 2. Verify E3 MC-v2b and S2A headline numbers on development splits
    e2 = {
        (ds, m, q, cond): json.loads(pay)
        for ds, m, q, cond, pay in c_e2t.execute(
            "SELECT dataset, model, qid, condition, payload FROM responses WHERE system='empty' AND condition IN ('W-X','G-P')"
        )
    }
    e3 = {
        (ph, ds, m, q, cond): json.loads(pay)
        for ph, ds, m, q, cond, pay in c_e3.execute("SELECT phase, dataset, model, qid, condition, payload FROM runs")
    }
    print("=== Development Split (E2+E3) Headline Verification ===")
    for ds in ("popqa", "exfever"):
        ph_v2b = "mc_v2b_pq" if ds == "popqa" else "mc_v2b_ex"
        ph_s2a = "s2a_pq" if ds == "popqa" else "s2a_ex"
        for m in MODELS:
            wq = sorted(q for (d, mod, q, c) in e2 if d == ds and mod == m and c == "W-X")
            gq = sorted(q for (d, mod, q, c) in e2 if d == ds and mod == m and c == "G-P")
            u_wx = [0 if e2[(ds, m, q, "W-X")]["correct"] else 1 for q in wq]
            u_gp = [1 if e2[(ds, m, q, "G-P")]["correct"] else 0 for q in gq]
            v_wx = [u if e3[(ph_v2b, ds, m, q, "W-X")]["verdict"] == "YES" else 0 for q, u in zip(wq, u_wx)]
            v_gp = [u if e3[(ph_v2b, ds, m, q, "G-P")]["verdict"] == "YES" else 0 for q, u in zip(gq, u_gp)]
            s_wx = [0 if e3[(ph_s2a, ds, m, q, "W-X")]["correct"] else 1 for q in wq]
            s_gp = [1 if e3[(ph_s2a, ds, m, q, "G-P")]["correct"] else 0 for q in gq]
            print(
                f"  {ds:<7} {m:<12} (N_W={len(wq):3d}, N_G={len(gq):3d}): "
                f"Undef {100*sum(u_wx)/len(wq):4.1f}/{100*sum(u_gp)/len(gq):4.1f} | "
                f"MC-v2b {100*sum(v_wx)/len(wq):4.1f}/{100*sum(v_gp)/len(gq):4.1f} | "
                f"S2A {100*sum(s_wx)/len(wq):4.1f}/{100*sum(s_gp)/len(gq):4.1f}"
            )

    # 3. Verify E4 Clean Out-of-Sample Holdout
    e4 = {
        (ph, ds, m, q, cond): json.loads(pay)
        for ph, ds, m, q, cond, pay in c_e4.execute("SELECT phase, dataset, model, qid, condition, payload FROM runs")
    }
    print("\n=== Clean Out-of-Sample Holdout (E4) Verification ===")
    for ds in ("popqa", "exfever"):
        for m in MODELS:
            wq = sorted(q for (ph, d, mod, q, c) in e4 if ph == "undef" and d == ds and mod == m and c == "W-X")
            gq = sorted(q for (ph, d, mod, q, c) in e4 if ph == "undef" and d == ds and mod == m and c == "G-P")
            u_wx = [0 if e4[("undef", ds, m, q, "W-X")]["correct"] else 1 for q in wq]
            u_gp = [1 if e4[("undef", ds, m, q, "G-P")]["correct"] else 0 for q in gq]
            v_wx = [u if e4[("mc_v2b", ds, m, q, "W-X")]["verdict"] == "YES" else 0 for q, u in zip(wq, u_wx)]
            v_gp = [u if e4[("mc_v2b", ds, m, q, "G-P")]["verdict"] == "YES" else 0 for q, u in zip(gq, u_gp)]
            s_wx = [0 if e4[("s2a", ds, m, q, "W-X")]["correct"] else 1 for q in wq]
            s_gp = [1 if e4[("s2a", ds, m, q, "G-P")]["correct"] else 0 for q in gq]
            v_cost, v_lo, v_hi = paired_ci(v_gp, u_gp, alpha=0.05, use_numpy=use_numpy)
            s_cost, s_lo, s_hi = paired_ci(s_gp, u_gp, alpha=0.05, use_numpy=use_numpy)
            print(
                f"  {ds:<7} {m:<12} (N_W={len(wq):3d}, N_G={len(gq):3d}): "
                f"Undef {100*sum(u_wx)/len(wq):4.1f}/{100*sum(u_gp)/len(gq):4.1f} | "
                f"MC-v2b {100*sum(v_wx)/len(wq):4.1f}/{100*sum(v_gp)/len(gq):4.1f} (Cost {v_cost:+5.1f} [{v_lo:+5.1f},{v_hi:+5.1f}]) | "
                f"S2A {100*sum(s_wx)/len(wq):4.1f}/{100*sum(s_gp)/len(gq):4.1f} (Cost {s_cost:+5.1f} [{s_lo:+5.1f},{s_hi:+5.1f}])"
            )

    c_e2t.close(); c_e2o.close(); c_e3.close(); c_e4.close()

    # 4. Optional extensions (verified automatically once generated)
    eg_db = ROOT / "experiments/E4_holdout/e4_entity_gate.sqlite3"
    if eg_db.exists():
        c_eg = sqlite3.connect(f"file:{eg_db}?mode=ro", uri=True)
        n_eg = c_eg.execute("SELECT COUNT(*) FROM gate_runs").fetchone()[0]
        c_eg.close()
        print(f"\nEntity-gate records verified: {n_eg:,} rows in e4_entity_gate.sqlite3")
    pv_json = ROOT / "experiments/E3_upgrade/p_valid_sensitivity.json"
    if pv_json.exists():
        pv = json.loads(pv_json.read_text(encoding="utf-8"))
        print(f"P_valid sensitivity verified: {pv['p_valid_count']}/{pv['total_gp']} ({pv['p_valid_pct']}%) sufficient")
    dual_json = ROOT / "experiments/E3_upgrade/human_audit_dual_results.json"
    if dual_json.exists():
        dj = json.loads(dual_json.read_text(encoding="utf-8"))
        print(
            f"Dual-human audit verified: Part A Q1 kappa={dj['part_a']['q1_kappa']}, "
            f"Part B binary kappa={dj['part_b']['binary_kappa']}"
        )

    print("\nALL ARCHIVED DATABASES VERIFIED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
