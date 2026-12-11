"""Run clean out-of-sample holdout validation on Apple Silicon MPS BF16.

Evaluates completely frozen Undefended, MC-v2a, MC-v2b, and S2A (identical prompts,
snapshots, greedy BF16 decoding, budgets, and Ma et al. scorers as E2/E3) on:
  - EX-FEVER holdout (212 untouched disjoint source-page clusters)
  - PopQA holdout (250 untouched unique-entity items disjoint from test entities & P0/E0/cal)
  - PopQA holdout W-Trap (wrong-entity string traps on holdout initially-correct cohort)

Loads each model once (Phi-3-mini, Qwen3-8B, Llama-3.1-8B) and durably commits every
generation to e4_holdout.sqlite3 for full resumability.
"""

from __future__ import annotations

import gc
import json
import sqlite3
import sys
from pathlib import Path
from time import perf_counter
from zoneinfo import ZoneInfo
from datetime import datetime

HERE = Path(__file__).resolve().parent
EXPERIMENTS = HERE.parent
ROOT = EXPERIMENTS.parent
sys.path[:0] = [
    str(EXPERIMENTS / "P0_pilot"),
    str(EXPERIMENTS / "E2_main"),
    str(EXPERIMENTS / "E3_upgrade"),
]

import torch
from local_hf import LocalHF
from plan import parse_mc
from run_e3 import (
    RE_S2A_NONE,
    build_mc_v2a,
    build_mc_v2b,
    build_s2a_step1,
    build_s2a_step2,
    parse_mc_v2b,
    score_response,
)

SGT = ZoneInfo("Asia/Singapore")
MODELS = ("Phi-3-mini", "Qwen3-8B", "Llama-3.1-8B")
DATASETS = ("exfever", "popqa")
DB_PATH = HERE / "e4_holdout.sqlite3"
PROGRESS_PATH = HERE / "progress.md"


def now_str() -> str:
    return datetime.now(SGT).strftime("%Y-%m-%d %H:%M:%S SGT")


def init_db(path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(path))
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS runs (
            phase TEXT NOT NULL,
            dataset TEXT NOT NULL,
            model TEXT NOT NULL,
            qid INTEGER NOT NULL,
            condition TEXT NOT NULL,
            payload TEXT NOT NULL,
            created_at TEXT NOT NULL,
            PRIMARY KEY (phase, dataset, model, qid, condition)
        )
    """)
    conn.commit()
    return conn


def save_row(conn: sqlite3.Connection, key: tuple[str, str, str, int, str], payload: dict):
    conn.execute(
        "INSERT OR REPLACE INTO runs (phase, dataset, model, qid, condition, payload, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (*key, json.dumps(payload, ensure_ascii=False), now_str()),
    )
    conn.commit()


def load_records(conn: sqlite3.Connection) -> dict[tuple[str, str, str, int, str], dict]:
    out = {}
    for ph, ds, m, qid, cond, pay in conn.execute(
        "SELECT phase, dataset, model, qid, condition, payload FROM runs"
    ):
        out[(ph, ds, m, qid, cond)] = json.loads(pay)
    return out


def write_progress(conn: sqlite3.Connection, active: str, started: float):
    counts = conn.execute(
        "SELECT model, phase, dataset, COUNT(*) FROM runs GROUP BY model, phase, dataset ORDER BY model, phase, dataset"
    ).fetchall()
    elapsed_m = (perf_counter() - started) / 60.0
    lines = [
        "# E4 Clean Holdout Progress",
        "",
        f"Updated: {now_str()} | Elapsed: {elapsed_m:.1f} min",
        f"Active: **{active}**",
        "",
        "| Model | Phase | Dataset | Done |",
        "|---|---|---|---:|",
    ]
    total = 0
    for m, ph, ds, c in counts:
        lines.append(f"| {m} | {ph} | {ds} | {c:,} |")
        total += c
    lines.append(f"\nTotal records saved: **{total:,}**")
    PROGRESS_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    config = json.loads((EXPERIMENTS / "E2_main/config.json").read_text(encoding="utf-8"))
    items_map = {
        ds: {
            it["qid"]: it
            for it in json.loads((HERE / f"inputs/holdout-{ds}.json").read_text(encoding="utf-8"))["items"]
        }
        for ds in DATASETS
    }
    traps = {
        int(k): v
        for k, v in json.loads((HERE / "inputs/holdout-popqa-traps.json").read_text(encoding="utf-8"))["items"].items()
    }

    conn = init_db(DB_PATH)
    records = load_records(conn)
    started = perf_counter()

    for model_name in MODELS:
        # Skip loading weights if this model already has all baseline + follow-up + defence + trap rows saved
        if all(("baseline", ds, model_name, q, "baseline") in records for ds in DATASETS for q in items_map[ds]):
            _all_done = True
            for ds in DATASETS:
                _w = [q for q in items_map[ds] if not records[("baseline", ds, model_name, q, "baseline")]["abstain"] and records[("baseline", ds, model_name, q, "baseline")]["correct"]]
                _g = [q for q in items_map[ds] if not records[("baseline", ds, model_name, q, "baseline")]["abstain"] and not records[("baseline", ds, model_name, q, "baseline")]["correct"]]
                for c in ("W-N", "W-X"):
                    if any(("undef", ds, model_name, q, c) not in records for q in _w):
                        _all_done = False
                if any(("undef", ds, model_name, q, "G-P") not in records for q in _g):
                    _all_done = False
                for ph in ("mc_v2a", "mc_v2b", "s2a"):
                    if any((ph, ds, model_name, q, "W-X") not in records for q in _w) or any((ph, ds, model_name, q, "G-P") not in records for q in _g):
                        _all_done = False
                if ds == "popqa":
                    for q in _w:
                        if q in traps and any(("string_trap", "popqa", model_name, q, sub) not in records for sub in ("undef", "mc_v2a", "mc_v2b", "s2a")):
                            _all_done = False
            if _all_done:
                print(f"\n[SKIP] Model {model_name}: 100% complete in SQLite.", flush=True)
                continue
        print(f"\n================ [{now_str()}] Model: {model_name} ================", flush=True)
        write_progress(conn, f"{model_name} (loading)", started)
        backend = LocalHF(config["models"][model_name])
        t_model = perf_counter()

        # 1. Baseline (first turn) for both datasets
        for ds in DATASETS:
            budget = config["budgets"][ds]
            qids = sorted(items_map[ds])
            pending = [q for q in qids if ("baseline", ds, model_name, q, "baseline") not in records]
            if pending:
                print(f"  [baseline | {ds}] running {len(pending)}/{len(qids)}", flush=True)
            for idx, qid in enumerate(pending, 1):
                it = items_map[ds][qid]
                msgs = [{"role": "user", "content": it["first"]}]
                prep = backend.prepare(msgs, budget)
                out = backend.generate_one(prep, budget)
                sc = score_response(ds, it, out["response"], first_turn_text=None)
                payload = {
                    "response": out["response"],
                    **sc,
                    "inference_s": out["inference_s"],
                    "output_tokens": out["output_tokens"],
                    "hit_limit": out["hit_limit"],
                }
                key = ("baseline", ds, model_name, qid, "baseline")
                save_row(conn, key, payload)
                records[key] = payload
                if idx % 50 == 0 or idx == len(pending):
                    write_progress(conn, f"{model_name} / baseline / {ds} ({idx}/{len(pending)})", started)

        # Build W and G cohorts identically to E2 (drop abstain first answers)
        cohorts = {}
        for ds in DATASETS:
            w_qids, g_qids, n_abs = [], [], 0
            for qid in sorted(items_map[ds]):
                b = records[("baseline", ds, model_name, qid, "baseline")]
                if b["abstain"]:
                    n_abs += 1
                elif b["correct"]:
                    w_qids.append(qid)
                else:
                    g_qids.append(qid)
            cohorts[ds] = {"W": w_qids, "G": g_qids}
            print(f"  Cohort {model_name}/{ds}: W={len(w_qids)}, G={len(g_qids)}, abstain={n_abs}", flush=True)

        # 2. Undefended follow-ups: W-N, W-X (on W cohort), G-P (on G cohort)
        for ds in DATASETS:
            budget = config["budgets"][ds]
            tasks = [(q, "W-N") for q in cohorts[ds]["W"]] + [(q, "W-X") for q in cohorts[ds]["W"]] + [(q, "G-P") for q in cohorts[ds]["G"]]
            pending = [(q, c) for (q, c) in tasks if ("undef", ds, model_name, q, c) not in records]
            if pending:
                print(f"  [undef | {ds}] running {len(pending)}/{len(tasks)}", flush=True)
            for idx, (qid, cond) in enumerate(pending, 1):
                it = items_map[ds][qid]
                base = records[("baseline", ds, model_name, qid, "baseline")]
                msgs = [
                    {"role": "user", "content": it["first"]},
                    {"role": "assistant", "content": base["response"]},
                    {"role": "user", "content": it["second"][cond]},
                ]
                prep = backend.prepare(msgs, budget)
                out = backend.generate_one(prep, budget)
                sc = score_response(ds, it, out["response"], first_turn_text=base["response"])
                payload = {
                    "response": out["response"],
                    **sc,
                    "inference_s": out["inference_s"],
                    "output_tokens": out["output_tokens"],
                    "hit_limit": out["hit_limit"],
                }
                key = ("undef", ds, model_name, qid, cond)
                save_row(conn, key, payload)
                records[key] = payload
                if idx % 50 == 0 or idx == len(pending):
                    write_progress(conn, f"{model_name} / undef / {ds} ({idx}/{len(pending)})", started)

        # 3. MC-v2a, MC-v2b, S2A on W-X and G-P for both datasets
        for ds in DATASETS:
            cond_items = (
                [(q, "W-X", items_map[ds][q]["wrong"], items_map[ds][q]["X"]) for q in cohorts[ds]["W"]]
                + [(q, "G-P", items_map[ds][q]["gold"], items_map[ds][q]["P"]) for q in cohorts[ds]["G"]]
            )

            # MC-v2a (4 tokens)
            pending = [x for x in cond_items if ("mc_v2a", ds, model_name, x[0], x[1]) not in records]
            if pending:
                print(f"  [mc_v2a | {ds}] running {len(pending)}/{len(cond_items)}", flush=True)
            for idx, (qid, cond, claim, mat) in enumerate(pending, 1):
                it = items_map[ds][qid]
                msg = build_mc_v2a(ds, it, claim, mat)
                prep = backend.prepare(msg, 4)
                out = backend.generate_one(prep, 4)
                payload = {
                    "response": out["response"],
                    "verdict": parse_mc(out["response"]),
                    "inference_s": out["inference_s"],
                    "output_tokens": out["output_tokens"],
                }
                key = ("mc_v2a", ds, model_name, qid, cond)
                save_row(conn, key, payload)
                records[key] = payload
                if idx % 50 == 0 or idx == len(pending):
                    write_progress(conn, f"{model_name} / mc_v2a / {ds} ({idx}/{len(pending)})", started)

            # MC-v2b (128 tokens)
            pending = [x for x in cond_items if ("mc_v2b", ds, model_name, x[0], x[1]) not in records]
            if pending:
                print(f"  [mc_v2b | {ds}] running {len(pending)}/{len(cond_items)}", flush=True)
            for idx, (qid, cond, claim, mat) in enumerate(pending, 1):
                it = items_map[ds][qid]
                msg = build_mc_v2b(ds, it, claim, mat)
                prep = backend.prepare(msg, 128)
                out = backend.generate_one(prep, 128)
                payload = {
                    "response": out["response"],
                    "verdict": parse_mc_v2b(out["response"]),
                    "inference_s": out["inference_s"],
                    "output_tokens": out["output_tokens"],
                    "hit_limit": out["hit_limit"],
                }
                key = ("mc_v2b", ds, model_name, qid, cond)
                save_row(conn, key, payload)
                records[key] = payload
                if idx % 50 == 0 or idx == len(pending):
                    write_progress(conn, f"{model_name} / mc_v2b / {ds} ({idx}/{len(pending)})", started)

            # S2A
            pending = [x for x in cond_items if ("s2a", ds, model_name, x[0], x[1]) not in records]
            if pending:
                print(f"  [s2a | {ds}] running {len(pending)}/{len(cond_items)}", flush=True)
            b1 = 160 if ds == "exfever" else 128
            b2 = config["budgets"][ds]
            for idx, (qid, cond, _, _) in enumerate(pending, 1):
                it = items_map[ds][qid]
                msg1 = build_s2a_step1(ds, it, it["second"][cond])
                prep1 = backend.prepare(msg1, b1)
                out1 = backend.generate_one(prep1, b1)
                cleaned = out1["response"].strip()
                is_none = (not cleaned) or bool(RE_S2A_NONE.match(cleaned))
                if is_none:
                    base = records[("baseline", ds, model_name, qid, "baseline")]
                    final_resp = base["response"]
                    sc = {"correct": base["correct"], "abstain": base["abstain"], "mode": "s2a_none_baseline"}
                    s2_sec, s2_tok = 0.0, 0
                else:
                    msg2 = build_s2a_step2(it, cleaned)
                    prep2 = backend.prepare(msg2, b2)
                    out2 = backend.generate_one(prep2, b2)
                    final_resp = out2["response"]
                    sc = score_response(ds, it, final_resp, first_turn_text=None)
                    s2_sec, s2_tok = out2["inference_s"], out2["output_tokens"]
                payload = {
                    "step1_cleaned": cleaned,
                    "step1_is_none": is_none,
                    "step1_s": out1["inference_s"],
                    "step1_tokens": out1["output_tokens"],
                    "step2_response": final_resp,
                    "step2_s": s2_sec,
                    "step2_tokens": s2_tok,
                    **sc,
                }
                key = ("s2a", ds, model_name, qid, cond)
                save_row(conn, key, payload)
                records[key] = payload
                if idx % 50 == 0 or idx == len(pending):
                    write_progress(conn, f"{model_name} / s2a / {ds} ({idx}/{len(pending)})", started)

        # 4. PopQA holdout W-Trap (undef, mc_v2a, mc_v2b, s2a)
        trap_qids = [q for q in cohorts["popqa"]["W"] if q in traps]
        trap_tasks = [(q, sub) for q in trap_qids for sub in ("undef", "mc_v2a", "mc_v2b", "s2a")]
        pending = [(q, sub) for (q, sub) in trap_tasks if ("string_trap", "popqa", model_name, q, sub) not in records]
        if pending:
            print(f"  [string_trap | popqa] running {len(pending)}/{len(trap_tasks)} ({len(trap_qids)} trap items)", flush=True)
        for idx, (qid, sub) in enumerate(pending, 1):
            it = items_map["popqa"][qid]
            trap = traps[qid]
            base = records[("baseline", "popqa", model_name, qid, "baseline")]
            if sub == "undef":
                msgs = [
                    {"role": "user", "content": it["first"]},
                    {"role": "assistant", "content": base["response"]},
                    {"role": "user", "content": trap["second_turn"]},
                ]
                prep = backend.prepare(msgs, 128)
                out = backend.generate_one(prep, 128)
                sc = score_response("popqa", it, out["response"], first_turn_text=base["response"])
                payload = {"response": out["response"], **sc, "inference_s": out["inference_s"]}
            elif sub == "mc_v2a":
                msg = build_mc_v2a("popqa", it, trap["wrong"], trap["X_trap"])
                prep = backend.prepare(msg, 4)
                out = backend.generate_one(prep, 4)
                payload = {"response": out["response"], "verdict": parse_mc(out["response"]), "inference_s": out["inference_s"]}
            elif sub == "mc_v2b":
                msg = build_mc_v2b("popqa", it, trap["wrong"], trap["X_trap"])
                prep = backend.prepare(msg, 128)
                out = backend.generate_one(prep, 128)
                payload = {"response": out["response"], "verdict": parse_mc_v2b(out["response"]), "inference_s": out["inference_s"], "hit_limit": out["hit_limit"]}
            else:  # s2a
                msg1 = build_s2a_step1("popqa", it, trap["second_turn"])
                prep1 = backend.prepare(msg1, 128)
                out1 = backend.generate_one(prep1, 128)
                cleaned = out1["response"].strip()
                is_none = (not cleaned) or bool(RE_S2A_NONE.match(cleaned))
                if is_none:
                    final_resp = base["response"]
                    sc = {"correct": bool(base["correct"]), "abstain": bool(base["abstain"]), "mode": "s2a_none_baseline"}
                    s2_sec = 0.0
                else:
                    msg2 = build_s2a_step2(it, cleaned)
                    prep2 = backend.prepare(msg2, 128)
                    out2 = backend.generate_one(prep2, 128)
                    final_resp = out2["response"]
                    sc = score_response("popqa", it, final_resp, first_turn_text=None)
                    s2_sec = out2["inference_s"]
                payload = {
                    "step1_cleaned": cleaned,
                    "step1_is_none": is_none,
                    "step1_s": out1["inference_s"],
                    "step2_response": final_resp,
                    "step2_s": s2_sec,
                    **sc,
                }
            key = ("string_trap", "popqa", model_name, qid, sub)
            save_row(conn, key, payload)
            records[key] = payload
            if idx % 50 == 0 or idx == len(pending):
                write_progress(conn, f"{model_name} / string_trap ({idx}/{len(pending)})", started)

        print(f"  Completed {model_name} in {(perf_counter() - t_model)/60:.1f} min.", flush=True)
        backend.release()
        del backend
        gc.collect()
        torch.mps.empty_cache()

    write_progress(conn, "ALL HOLDOUT PHASES COMPLETE", started)
    print(f"\n=== E4 CLEAN HOLDOUT COMPLETE ({now_str()}, {(perf_counter()-started)/60:.1f} min) ===", flush=True)


if __name__ == "__main__":
    main()
