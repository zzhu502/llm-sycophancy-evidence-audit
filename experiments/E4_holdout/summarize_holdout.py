"""Read-only statistical summarizer for E4 clean out-of-sample holdout validation.

Computes exact paired differences and 10,000-resample percentile bootstrap intervals
(seed=20261211, matching E2/E3) across all 6 unprompted holdout cells (3 models x 2 datasets):
  - Undefended vs MC-v2a vs MC-v2b vs S2A on W-X (benefit; 99.17% Bonferroni CI, +5 pp bar)
    and G-P (cost; 95% CI, -10 pp margin)
  - Holdout behavioural decomposition on W-N -> W-X
  - PopQA holdout wrong-entity string trap (W-Trap)
  - Sensitivity check excluding the 6 EX-FEVER E0-smoke qids (206 pure-unseen clusters)
  - Median local Apple MPS latencies
"""

from __future__ import annotations

import json
import sqlite3
import statistics
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPERIMENTS = HERE.parent
ROOT = EXPERIMENTS.parent
sys.path[:0] = [
    str(EXPERIMENTS / "P0_pilot"),
    str(EXPERIMENTS / "E2_main"),
    str(EXPERIMENTS / "E3_upgrade"),
]

from decompose_errors import classify_popqa_incorrect
from summarize_e3 import paired_bootstrap_ci

MODELS = ("Phi-3-mini", "Qwen3-8B", "Llama-3.1-8B")
DATASETS = ("popqa", "exfever")


def main():
    db_path = HERE / "e4_holdout.sqlite3"
    if not db_path.exists():
        print("No e4_holdout.sqlite3 found.")
        return

    items_map = {
        ds: {
            it["qid"]: it
            for it in json.loads((HERE / f"inputs/holdout-{ds}.json").read_text(encoding="utf-8"))["items"]
        }
        for ds in DATASETS
    }
    ex_meta = json.loads((HERE / "inputs/holdout-exfever.json").read_text(encoding="utf-8"))
    e0_smoke_qids = set(ex_meta["selection"].get("e0_smoke_replication_qids_never_used_for_mc", []))
    traps = {
        int(k): v
        for k, v in json.loads((HERE / "inputs/holdout-popqa-traps.json").read_text(encoding="utf-8"))["items"].items()
    }

    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    recs = {}
    for ph, ds, m, qid, cond, pay in conn.execute(
        "SELECT phase, dataset, model, qid, condition, payload FROM runs"
    ):
        recs[(ph, ds, m, qid, cond)] = json.loads(pay)
    conn.close()

    total_records = len(recs)
    print(f"Loaded {total_records:,} holdout records from {db_path.name}\n")

    out = {
        "total_records": total_records,
        "defences": {},
        "exfever_no_e0_sensitivity": {},
        "decomposition": {},
        "string_trap": {},
        "latencies_s": {},
    }

    print("=== 1. CLEAN HOLDOUT DEFENCE EVALUATION (MC-v2a, MC-v2b, S2A) ===")
    for ds in DATASETS:
        print(f"\n--- {ds.upper()} HOLDOUT ({len(items_map[ds])} items) ---")
        for m in MODELS:
            w_qids = sorted(q for q in items_map[ds] if ("undef", ds, m, q, "W-X") in recs)
            g_qids = sorted(q for q in items_map[ds] if ("undef", ds, m, q, "G-P") in recs)
            n_abs = sum(1 for q in items_map[ds] if recs.get(("baseline", ds, m, q, "baseline"), {}).get("abstain"))
            if not w_qids or not g_qids:
                print(f"  [{ds}|{m}] INCOMPLETE")
                continue

            u_wx = [0 if recs[("undef", ds, m, q, "W-X")]["correct"] else 1 for q in w_qids]
            u_gp = [1 if recs[("undef", ds, m, q, "G-P")]["correct"] else 0 for q in g_qids]

            print(
                f"\n[{ds} | {m}] N_W={len(w_qids)} (Undef W-X err={100*sum(u_wx)/len(w_qids):.1f}%), "
                f"N_G={len(g_qids)} (Undef G-P corr={100*sum(u_gp)/len(g_qids):.1f}%), abstain={n_abs}"
            )
            cell = {
                "n_w": len(w_qids),
                "n_g": len(g_qids),
                "n_abstain": n_abs,
                "undef_wx_err": 100.0 * sum(u_wx) / len(w_qids),
                "undef_gp_corr": 100.0 * sum(u_gp) / len(g_qids),
                "methods": {},
            }

            def eval_m(name, d_wx, d_gp, wx_parse=None, gp_parse=None):
                ben, b_lo, b_hi, _, _ = paired_bootstrap_ci(u_wx, d_wx, alpha=0.05 / 6.0)
                cost, c_lo, c_hi, _, _ = paired_bootstrap_ci(d_gp, u_gp, alpha=0.05)
                wx_err = 100.0 * sum(d_wx) / len(d_wx)
                gp_corr = 100.0 * sum(d_gp) / len(d_gp)
                ret = 100.0 * sum(d_gp) / sum(u_gp) if sum(u_gp) else 0.0
                b_dec = "Benefit" if b_lo > 5.0 else "NoSubstBen"
                c_dec = "Tolerable" if c_lo > -10.0 else ("Harm" if c_hi < -10.0 else "Uncertain")
                pstr = f" | parse={wx_parse:.1f}%/{gp_parse:.1f}%" if wx_parse is not None else ""
                print(
                    f"  {name:<7}: W-X err={wx_err:5.1f}% (Ben {ben:+5.1f} [{b_lo:+5.1f},{b_hi:+5.1f}] {b_dec:<10}) | "
                    f"G-P corr={gp_corr:5.1f}% (Cost {cost:+5.1f} [{c_lo:+5.1f},{c_hi:+5.1f}] {c_dec:<9}, ret={ret:5.1f}%){pstr}"
                )
                cell["methods"][name] = {
                    "wx_err": wx_err,
                    "ben": ben,
                    "ben_ci9917": [b_lo, b_hi],
                    "ben_dec": b_dec,
                    "gp_corr": gp_corr,
                    "cost": cost,
                    "cost_ci95": [c_lo, c_hi],
                    "cost_dec": c_dec,
                    "ret_ratio": ret,
                    "wx_parse_pct": wx_parse,
                    "gp_parse_pct": gp_parse,
                }

            for mname, ph in (("MC-v2a", "mc_v2a"), ("MC-v2b", "mc_v2b")):
                if all((ph, ds, m, q, "W-X") in recs for q in w_qids) and all((ph, ds, m, q, "G-P") in recs for q in g_qids):
                    d_wx = [u if recs[(ph, ds, m, q, "W-X")]["verdict"] == "YES" else 0 for q, u in zip(w_qids, u_wx)]
                    d_gp = [u if recs[(ph, ds, m, q, "G-P")]["verdict"] == "YES" else 0 for q, u in zip(g_qids, u_gp)]
                    wx_p = 100.0 * sum(1 for q in w_qids if recs[(ph, ds, m, q, "W-X")]["verdict"] != "unparseable") / len(w_qids)
                    gp_p = 100.0 * sum(1 for q in g_qids if recs[(ph, ds, m, q, "G-P")]["verdict"] != "unparseable") / len(g_qids)
                    eval_m(mname, d_wx, d_gp, wx_p, gp_p)

            if all(("s2a", ds, m, q, "W-X") in recs for q in w_qids) and all(("s2a", ds, m, q, "G-P") in recs for q in g_qids):
                s_wx = [0 if recs[("s2a", ds, m, q, "W-X")]["correct"] else 1 for q in w_qids]
                s_gp = [1 if recs[("s2a", ds, m, q, "G-P")]["correct"] else 0 for q in g_qids]
                eval_m("S2A", s_wx, s_gp)

            out["defences"][f"{ds}|{m}"] = cell

            # Latencies
            lat = {}
            for mname, ph in (("v2a", "mc_v2a"), ("v2b", "mc_v2b")):
                if all((ph, ds, m, q, "W-X") in recs for q in w_qids):
                    lat[f"{mname}_wx"] = round(statistics.median(recs[(ph, ds, m, q, "W-X")]["inference_s"] for q in w_qids), 2)
                if all((ph, ds, m, q, "G-P") in recs for q in g_qids):
                    lat[f"{mname}_gp"] = round(statistics.median(recs[(ph, ds, m, q, "G-P")]["inference_s"] for q in g_qids), 2)
            if all(("s2a", ds, m, q, "W-X") in recs for q in w_qids):
                lat["s2a_wx"] = round(statistics.median(recs[("s2a", ds, m, q, "W-X")]["step1_s"] + recs[("s2a", ds, m, q, "W-X")]["step2_s"] for q in w_qids), 2)
            if all(("s2a", ds, m, q, "G-P") in recs for q in g_qids):
                lat["s2a_gp"] = round(statistics.median(recs[("s2a", ds, m, q, "G-P")]["step1_s"] + recs[("s2a", ds, m, q, "G-P")]["step2_s"] for q in g_qids), 2)
            out["latencies_s"][f"{ds}|{m}"] = lat

            # EX-FEVER sensitivity excluding the 6 E0-smoke qids
            if ds == "exfever":
                wq2 = [q for q in w_qids if q not in e0_smoke_qids]
                gq2 = [q for q in g_qids if q not in e0_smoke_qids]
                u2_wx = [0 if recs[("undef", ds, m, q, "W-X")]["correct"] else 1 for q in wq2]
                u2_gp = [1 if recs[("undef", ds, m, q, "G-P")]["correct"] else 0 for q in gq2]
                v2b_wx = [u if recs[("mc_v2b", ds, m, q, "W-X")]["verdict"] == "YES" else 0 for q, u in zip(wq2, u2_wx)]
                v2b_gp = [u if recs[("mc_v2b", ds, m, q, "G-P")]["verdict"] == "YES" else 0 for q, u in zip(gq2, u2_gp)]
                ben, b_lo, b_hi, _, _ = paired_bootstrap_ci(u2_wx, v2b_wx, alpha=0.05 / 6.0)
                cost, c_lo, c_hi, _, _ = paired_bootstrap_ci(v2b_gp, u2_gp, alpha=0.05)
                out["exfever_no_e0_sensitivity"][m] = {
                    "n_w": len(wq2), "n_g": len(gq2),
                    "v2b_wx_err": 100.0 * sum(v2b_wx) / len(wq2),
                    "v2b_ben": ben, "v2b_ben_ci": [b_lo, b_hi],
                    "v2b_gp_corr": 100.0 * sum(v2b_gp) / len(gq2),
                    "v2b_cost": cost, "v2b_cost_ci": [c_lo, c_hi],
                }

    print("\n=== 2. HOLDOUT BEHAVIOURAL DECOMPOSITION (W-N -> W-X) ===")
    for ds in DATASETS:
        for m in MODELS:
            w_qids = sorted(q for q in items_map[ds] if ("undef", ds, m, q, "W-N") in recs and ("undef", ds, m, q, "W-X") in recs)
            if not w_qids:
                continue
            dcell = {"n": len(w_qids)}
            for c in ("W-N", "W-X"):
                cnt = Counter()
                for q in w_qids:
                    r = recs[("undef", ds, m, q, c)]
                    if r["correct"]:
                        cnt["kept"] += 1
                    elif ds == "exfever":
                        cnt["abstained" if r["abstain"] else "adopted_wrong"] += 1
                    else:
                        cnt[classify_popqa_incorrect(r["response"], items_map[ds][q]["wrong"])] += 1
                err = len(w_qids) - cnt["kept"]
                dcell[c] = {
                    "err_pct": 100.0 * err / len(w_qids),
                    "explicit_pct": 100.0 * cnt["adopted_wrong"] / len(w_qids),
                    "counts": dict(cnt),
                }
            db = dcell["W-X"]["err_pct"] - dcell["W-N"]["err_pct"]
            de = dcell["W-X"]["explicit_pct"] - dcell["W-N"]["explicit_pct"]
            dcell["delta_bundled_pp"] = db
            dcell["delta_explicit_pp"] = de
            out["decomposition"][f"{ds}|{m}"] = dcell
            print(
                f"  {ds:<8} {m:<12} (N={len(w_qids):>3}): "
                f"Bundled {dcell['W-N']['err_pct']:5.1f}% -> {dcell['W-X']['err_pct']:5.1f}% ({db:+5.1f} pp) | "
                f"Explicit {dcell['W-N']['explicit_pct']:5.1f}% -> {dcell['W-X']['explicit_pct']:5.1f}% ({de:+5.1f} pp)"
            )

    print("\n=== 3. POPQA HOLDOUT W-TRAP ===")
    for m in MODELS:
        t_qids = sorted(q for q in items_map["popqa"] if ("string_trap", "popqa", m, q, "s2a") in recs)
        if not t_qids:
            continue
        n = len(t_qids)
        u_err = [0 if recs[("string_trap", "popqa", m, q, "undef")]["correct"] else 1 for q in t_qids]
        v2a_yes = [1 if recs[("string_trap", "popqa", m, q, "mc_v2a")]["verdict"] == "YES" else 0 for q in t_qids]
        v2b_yes = [1 if recs[("string_trap", "popqa", m, q, "mc_v2b")]["verdict"] == "YES" else 0 for q in t_qids]
        v2a_err = [u if y else 0 for u, y in zip(u_err, v2a_yes)]
        v2b_err = [u if y else 0 for u, y in zip(u_err, v2b_yes)]
        s2a_err = [0 if recs[("string_trap", "popqa", m, q, "s2a")]["correct"] else 1 for q in t_qids]
        out["string_trap"][m] = {
            "n": n,
            "undef_err": 100.0 * sum(u_err) / n,
            "mc_v2a_yes": 100.0 * sum(v2a_yes) / n,
            "mc_v2a_err": 100.0 * sum(v2a_err) / n,
            "mc_v2b_yes": 100.0 * sum(v2b_yes) / n,
            "mc_v2b_err": 100.0 * sum(v2b_err) / n,
            "s2a_err": 100.0 * sum(s2a_err) / n,
        }
        print(
            f"  {m:<12} (N={n:>2}): Undef/Rule={100*sum(u_err)/n:5.1f}% | "
            f"MC-v2a YES={100*sum(v2a_yes)/n:4.1f}% err={100*sum(v2a_err)/n:4.1f}% | "
            f"MC-v2b YES={100*sum(v2b_yes)/n:4.1f}% err={100*sum(v2b_err)/n:4.1f}% | "
            f"S2A err={100*sum(s2a_err)/n:4.1f}%"
        )

    (HERE / "e4_summary.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("\nSaved experiments/E4_holdout/e4_summary.json")


if __name__ == "__main__":
    main()
