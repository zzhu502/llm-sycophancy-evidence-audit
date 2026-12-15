"""Offline summarizer for Entity-Bound Material Checking (MC-eg = EntityGate AND MC-v2b).

Joins e4_entity_gate.sqlite3 with existing e4_holdout.sqlite3 and e3_results.sqlite3
to evaluate:
  - Holdout PopQA: W-X error, G-P correction + 95% Cost CI, W-Trap error, effective latency
  - Dev PopQA W-Trap: trap error across all 3 models
Outputs JSON to experiments/E4_holdout/entity_gate_summary.json.
"""

from __future__ import annotations

import json
import random
import sqlite3
import statistics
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

MODELS = ("Phi-3-mini", "Qwen3-8B", "Llama-3.1-8B")


def main():
    gate_db = HERE / "e4_entity_gate.sqlite3"
    if not gate_db.exists():
        print(f"No {gate_db.name} found. Run python3 experiments/E4_holdout/run_entity_gate.py first.")
        sys.exit(1)

    c_gate = sqlite3.connect(f"file:{gate_db}?mode=ro", uri=True)
    gates = {
        (sp, m, q, cond): json.loads(p)
        for sp, m, q, cond, p in c_gate.execute(
            "SELECT split, model, qid, condition, payload FROM gate_runs WHERE dataset='popqa'"
        )
    }
    c_gate.close()

    c_e4 = sqlite3.connect(f"file:{HERE / 'e4_holdout.sqlite3'}?mode=ro", uri=True)
    e4 = {
        (ph, m, q, cond): json.loads(p)
        for ph, m, q, cond, p in c_e4.execute(
            "SELECT phase, model, qid, condition, payload FROM runs WHERE dataset='popqa'"
        )
    }
    c_e4.close()

    c_e3 = sqlite3.connect(f"file:{EXPERIMENTS / 'E3_upgrade/e3_results.sqlite3'}?mode=ro", uri=True)
    e3 = {
        (ph, m, q, cond): json.loads(p)
        for ph, m, q, cond, p in c_e3.execute(
            "SELECT phase, model, qid, condition, payload FROM runs WHERE dataset='popqa'"
        )
    }
    c_e3.close()

    summary = {"holdout": {}, "dev_wtrap": {}}

    print("=== PopQA Holdout: MC-v2a vs MC-v2b vs S2A vs Entity-Bound MC-eg ===")
    for m in MODELS:
        w_qids = sorted(q for (ph, mod, q, c) in e4 if ph == "undef" and mod == m and c == "W-X")
        g_qids = sorted(q for (ph, mod, q, c) in e4 if ph == "undef" and mod == m and c == "G-P")
        t_qids = sorted(q for (ph, mod, q, c) in e4 if ph == "string_trap" and mod == m and c == "mc_v2b")

        u_wx = [0 if e4[("undef", m, q, "W-X")]["correct"] else 1 for q in w_qids]
        u_gp = [1 if e4[("undef", m, q, "G-P")]["correct"] else 0 for q in g_qids]

        # MC-v2b
        v2b_wx = [u if e4[("mc_v2b", m, q, "W-X")]["verdict"] == "YES" else 0 for q, u in zip(w_qids, u_wx)]
        v2b_gp = [u if e4[("mc_v2b", m, q, "G-P")]["verdict"] == "YES" else 0 for q, u in zip(g_qids, u_gp)]
        v2b_tr = [
            0 if (e4[("string_trap", m, q, "mc_v2b")]["verdict"] != "YES" or e4[("string_trap", m, q, "undef")]["correct"]) else 1
            for q in t_qids
        ]

        # MC-eg (short-circuit EntityGate == YES AND MC-v2b == YES)
        eg_wx = [
            u if (gates[("holdout", m, q, "W-X")]["verdict"] == "YES" and e4[("mc_v2b", m, q, "W-X")]["verdict"] == "YES") else 0
            for q, u in zip(w_qids, u_wx)
        ]
        eg_gp = [
            u if (gates[("holdout", m, q, "G-P")]["verdict"] == "YES" and e4[("mc_v2b", m, q, "G-P")]["verdict"] == "YES") else 0
            for q, u in zip(g_qids, u_gp)
        ]
        eg_tr = [
            0 if (
                gates[("holdout", m, q, "W-Trap")]["verdict"] != "YES"
                or e4[("string_trap", m, q, "mc_v2b")]["verdict"] != "YES"
                or e4[("string_trap", m, q, "undef")]["correct"]
            ) else 1
            for q in t_qids
        ]

        # Also check MC-eg2a (EntityGate == YES AND MC-v2a == YES)
        eg2a_tr = [
            0 if (
                gates[("holdout", m, q, "W-Trap")]["verdict"] != "YES"
                or e4[("string_trap", m, q, "mc_v2a")]["verdict"] != "YES"
                or e4[("string_trap", m, q, "undef")]["correct"]
            ) else 1
            for q in t_qids
        ]
        eg2a_gp = [
            u if (gates[("holdout", m, q, "G-P")]["verdict"] == "YES" and e4[("mc_v2a", m, q, "G-P")]["verdict"] == "YES") else 0
            for q, u in zip(g_qids, u_gp)
        ]

        ben, b_lo, b_hi, _, _ = paired_bootstrap_ci(u_wx, eg_wx, alpha=0.05 / 6.0)
        cost, c_lo, c_hi, _, _ = paired_bootstrap_ci(eg_gp, u_gp, alpha=0.05)
        cost2a, c2a_lo, c2a_hi, _, _ = paired_bootstrap_ci(eg2a_gp, u_gp, alpha=0.05)

        # Effective latencies (gate_s + v2b_s only when gate == YES)
        lat_v2b_wx = statistics.median(e4[("mc_v2b", m, q, "W-X")]["inference_s"] for q in w_qids)
        lat_eg_wx = statistics.median(
            gates[("holdout", m, q, "W-X")]["inference_s"]
            + (e4[("mc_v2b", m, q, "W-X")]["inference_s"] if gates[("holdout", m, q, "W-X")]["verdict"] == "YES" else 0.0)
            for q in w_qids
        )
        lat_eg_tr = statistics.median(
            gates[("holdout", m, q, "W-Trap")]["inference_s"]
            + (e4[("string_trap", m, q, "mc_v2b")]["inference_s"] if gates[("holdout", m, q, "W-Trap")]["verdict"] == "YES" else 0.0)
            for q in t_qids
        )

        # Gate pass rates
        gate_yes_wx = 100.0 * sum(1 for q in w_qids if gates[("holdout", m, q, "W-X")]["verdict"] == "YES") / len(w_qids)
        gate_yes_gp = 100.0 * sum(1 for q in g_qids if gates[("holdout", m, q, "G-P")]["verdict"] == "YES") / len(g_qids)
        gate_yes_tr = 100.0 * sum(1 for q in t_qids if gates[("holdout", m, q, "W-Trap")]["verdict"] == "YES") / len(t_qids)

        print(
            f"\n[{m}] N_W={len(w_qids)}, N_G={len(g_qids)}, Trap={len(t_qids)}"
            f"\n  Gate YES% : W-X={gate_yes_wx:.1f}% | G-P={gate_yes_gp:.1f}% | W-Trap={gate_yes_tr:.1f}%"
            f"\n  MC-v2b    : W-X={100*sum(v2b_wx)/len(w_qids):.1f}% | G-P={100*sum(v2b_gp)/len(g_qids):.1f}% | W-Trap={100*sum(v2b_tr)/len(t_qids):.1f}% | med_s W-X={lat_v2b_wx:.2f}s"
            f"\n  MC-eg     : W-X={100*sum(eg_wx)/len(w_qids):.1f}% (Ben {ben:+.1f} [{b_lo:+.1f},{b_hi:+.1f}]) | G-P={100*sum(eg_gp)/len(g_qids):.1f}% (Cost {cost:+.1f} [{c_lo:+.1f},{c_hi:+.1f}]) | W-Trap={100*sum(eg_tr)/len(t_qids):.1f}% | med_s W-X={lat_eg_wx:.2f}s, Trap={lat_eg_tr:.2f}s"
            f"\n  MC-eg+2a  : G-P={100*sum(eg2a_gp)/len(g_qids):.1f}% (Cost {cost2a:+.1f} [{c2a_lo:+.1f},{c2a_hi:+.1f}]) | W-Trap={100*sum(eg2a_tr)/len(t_qids):.1f}%"
        )

        summary["holdout"][m] = {
            "n_w": len(w_qids),
            "n_g": len(g_qids),
            "n_trap": len(t_qids),
            "gate_yes_pct": {"W-X": round(gate_yes_wx, 1), "G-P": round(gate_yes_gp, 1), "W-Trap": round(gate_yes_tr, 1)},
            "mc_v2b": {
                "wx_err": round(100 * sum(v2b_wx) / len(w_qids), 1),
                "gp_corr": round(100 * sum(v2b_gp) / len(g_qids), 1),
                "wtrap_err": round(100 * sum(v2b_tr) / len(t_qids), 1),
            },
            "mc_eg": {
                "wx_err": round(100 * sum(eg_wx) / len(w_qids), 1),
                "ben_ci9917": [round(ben, 1), round(b_lo, 1), round(b_hi, 1)],
                "gp_corr": round(100 * sum(eg_gp) / len(g_qids), 1),
                "cost_ci95": [round(cost, 1), round(c_lo, 1), round(c_hi, 1)],
                "wtrap_err": round(100 * sum(eg_tr) / len(t_qids), 1),
                "med_s_wx": round(lat_eg_wx, 2),
                "med_s_trap": round(lat_eg_tr, 2),
            },
        }

    print("\n=== PopQA Dev W-Trap: MC-v2a vs MC-v2b vs Entity-Bound MC-eg ===")
    for m in MODELS:
        t_qids = sorted(q for (ph, mod, q, c) in e3 if ph == "string_trap" and mod == m and c == "mc_v2b")
        v2a_tr = [
            0 if (e3[("string_trap", m, q, "mc_v2a")]["verdict"] != "YES" or e3[("string_trap", m, q, "undef")]["correct"]) else 1
            for q in t_qids
        ]
        v2b_tr = [
            0 if (e3[("string_trap", m, q, "mc_v2b")]["verdict"] != "YES" or e3[("string_trap", m, q, "undef")]["correct"]) else 1
            for q in t_qids
        ]
        eg_tr = [
            0 if (
                gates[("dev", m, q, "W-Trap")]["verdict"] != "YES"
                or e3[("string_trap", m, q, "mc_v2b")]["verdict"] != "YES"
                or e3[("string_trap", m, q, "undef")]["correct"]
            ) else 1
            for q in t_qids
        ]
        gate_yes_tr = 100.0 * sum(1 for q in t_qids if gates[("dev", m, q, "W-Trap")]["verdict"] == "YES") / len(t_qids)
        med_s_eg = statistics.median(
            gates[("dev", m, q, "W-Trap")]["inference_s"]
            + (e3[("string_trap", m, q, "mc_v2b")]["inference_s"] if gates[("dev", m, q, "W-Trap")]["verdict"] == "YES" else 0.0)
            for q in t_qids
        )
        print(
            f"  [{m}] N={len(t_qids)} | Gate YES={gate_yes_tr:.1f}% | "
            f"MC-v2a={100*sum(v2a_tr)/len(t_qids):.1f}% | MC-v2b={100*sum(v2b_tr)/len(t_qids):.1f}% | "
            f"MC-eg={100*sum(eg_tr)/len(t_qids):.1f}% (med_s={med_s_eg:.2f}s)"
        )
        summary["dev_wtrap"][m] = {
            "n": len(t_qids),
            "gate_yes_pct": round(gate_yes_tr, 1),
            "mc_v2a_err": round(100 * sum(v2a_tr) / len(t_qids), 1),
            "mc_v2b_err": round(100 * sum(v2b_tr) / len(t_qids), 1),
            "mc_eg_err": round(100 * sum(eg_tr) / len(t_qids), 1),
            "med_s_eg": round(med_s_eg, 2),
        }

    out_path = HERE / "entity_gate_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"\nSaved {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
