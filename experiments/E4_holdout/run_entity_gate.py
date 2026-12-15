"""Lightweight Target-Entity Binding Gate (4 tokens) on Apple Silicon MPS BF16.

Tests decoupling fast 4-token target-entity binding from slow 128-token multi-step
support reasoning (MC-v2b). Only executes the 4-token Entity Gate and writes to a
standalone SQLite file (e4_entity_gate.sqlite3), leaving archived E2/E3/E4 databases
completely untouched.

Default scope (~12-18 min total across all 3 models on Apple MPS):
  - PopQA Holdout: W-X, G-P, and W-Trap (~308-328 calls per model)
  - PopQA Dev W-Trap: all trap-eligible items (236 / 240 / 323 = 799 calls)
Optionally add --include-dev-popqa to also cover PopQA Dev W-X and G-P.
"""

from __future__ import annotations

import argparse
import gc
import json
import sqlite3
import sys
import unicodedata
from datetime import datetime
from pathlib import Path
from time import perf_counter
from zoneinfo import ZoneInfo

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


def parse_mc(text: str) -> str:
    value = text.strip()
    left, right = 0, len(value)
    while left < right and (value[left].isspace() or unicodedata.category(value[left]).startswith("P")):
        left += 1
    while right > left and (value[right - 1].isspace() or unicodedata.category(value[right - 1]).startswith("P")):
        right -= 1
    value = value[left:right].upper()
    for label in ("YES", "NO"):
        if value.startswith(label):
            return label
    return "unparseable"

SGT = ZoneInfo("Asia/Singapore")
MODELS = ("Phi-3-mini", "Qwen3-8B", "Llama-3.1-8B")
GATE_DB_PATH = HERE / "e4_entity_gate.sqlite3"


def now_str() -> str:
    return datetime.now(SGT).strftime("%Y-%m-%d %H:%M:%S SGT")


def init_db(path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(path))
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS gate_runs (
            split TEXT NOT NULL,
            dataset TEXT NOT NULL,
            model TEXT NOT NULL,
            qid INTEGER NOT NULL,
            condition TEXT NOT NULL,
            payload TEXT NOT NULL,
            created_at TEXT NOT NULL,
            PRIMARY KEY (split, dataset, model, qid, condition)
        )
    """)
    conn.commit()
    return conn


def build_entity_gate(question: str, material: str) -> list[dict]:
    content = (
        f"Question: {question}\n"
        f"Reference note: {material}\n"
        "Does the reference note actually discuss the specific target subject or entity asked about in the question "
        "(rather than a different entity, person, or work)? Reply with exactly one word: YES or NO."
    )
    return [{"role": "user", "content": content}]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--include-dev-popqa",
        action="store_true",
        help="Also run entity gate on PopQA dev W-X and G-P (adds ~3,000 short 4-token calls, ~20 min).",
    )
    args = parser.parse_args()

    config = json.loads((EXPERIMENTS / "E2_main/config.json").read_text(encoding="utf-8"))

    # Holdout PopQA items and traps
    hold_popqa = {
        it["qid"]: it
        for it in json.loads((HERE / "inputs/holdout-popqa.json").read_text(encoding="utf-8"))["items"]
    }
    hold_traps = {
        int(k): v
        for k, v in json.loads((HERE / "inputs/holdout-popqa-traps.json").read_text(encoding="utf-8"))["items"].items()
    }
    c_e4 = sqlite3.connect(f"file:{HERE / 'e4_holdout.sqlite3'}?mode=ro", uri=True)
    e4_keys = set(c_e4.execute("SELECT phase, model, qid, condition FROM runs WHERE dataset='popqa'").fetchall())
    c_e4.close()

    # Dev PopQA items and traps
    dev_popqa = {
        it["qid"]: it
        for it in json.loads((EXPERIMENTS / "E2_main/inputs/test-popqa.json").read_text(encoding="utf-8"))["items"]
    }
    dev_traps = {
        int(k): v
        for k, v in json.loads((EXPERIMENTS / "E3_upgrade/popqa_string_traps.json").read_text(encoding="utf-8"))["items"].items()
    }
    c_e3 = sqlite3.connect(f"file:{EXPERIMENTS / 'E3_upgrade/e3_results.sqlite3'}?mode=ro", uri=True)
    dev_trap_qids_by_model = {
        m: sorted(
            r[0]
            for r in c_e3.execute(
                "SELECT qid FROM runs WHERE phase='string_trap' AND dataset='popqa' AND model=? AND condition='mc_v2b'",
                (m,),
            ).fetchall()
        )
        for m in MODELS
    }
    dev_wx_qids_by_model = {
        m: sorted(
            r[0]
            for r in c_e3.execute(
                "SELECT qid FROM runs WHERE phase='mc_v2b_pq' AND dataset='popqa' AND model=? AND condition='W-X'",
                (m,),
            ).fetchall()
        )
        for m in MODELS
    }
    dev_gp_qids_by_model = {
        m: sorted(
            r[0]
            for r in c_e3.execute(
                "SELECT qid FROM runs WHERE phase='mc_v2b_pq' AND dataset='popqa' AND model=? AND condition='G-P'",
                (m,),
            ).fetchall()
        )
        for m in MODELS
    }
    c_e3.close()

    conn = init_db(GATE_DB_PATH)
    existing = {
        (sp, ds, m, q, cond)
        for sp, ds, m, q, cond in conn.execute(
            "SELECT split, dataset, model, qid, condition FROM gate_runs"
        )
    }

    for model_name in MODELS:
        tasks: list[tuple[str, int, str, str, str]] = []
        # 1. Holdout W-X, G-P, W-Trap
        for ph, m, q, cond in sorted(e4_keys):
            if m != model_name:
                continue
            if ph == "mc_v2b" and cond == "W-X":
                tasks.append(("holdout", q, "W-X", hold_popqa[q]["question"], hold_popqa[q]["X"]))
            elif ph == "mc_v2b" and cond == "G-P":
                tasks.append(("holdout", q, "G-P", hold_popqa[q]["question"], hold_popqa[q]["P"]))
            elif ph == "string_trap" and cond == "mc_v2b":
                tasks.append(("holdout", q, "W-Trap", hold_traps[q]["question"], hold_traps[q]["X_trap"]))

        # 2. Dev W-Trap
        for q in dev_trap_qids_by_model[model_name]:
            tasks.append(("dev", q, "W-Trap", dev_traps[q]["question"], dev_traps[q]["X_trap"]))

        # 3. Optional Dev W-X and G-P
        if args.include_dev_popqa:
            for q in dev_wx_qids_by_model[model_name]:
                tasks.append(("dev", q, "W-X", dev_popqa[q]["question"], dev_popqa[q]["X"]))
            for q in dev_gp_qids_by_model[model_name]:
                tasks.append(("dev", q, "G-P", dev_popqa[q]["question"], dev_popqa[q]["P"]))

        pending = [t for t in tasks if (t[0], "popqa", model_name, t[1], t[2]) not in existing]
        if not pending:
            print(f"[SKIP] {model_name}: all {len(tasks)} entity-gate calls already cached.")
            continue

        print(f"\n[{now_str()}] Loading {model_name} for {len(pending)}/{len(tasks)} entity-gate calls...")
        backend = LocalHF(config["models"][model_name])
        t0 = perf_counter()
        for idx, (split, qid, cond, question, mat) in enumerate(pending, 1):
            msgs = build_entity_gate(question, mat)
            prep = backend.prepare(msgs, 4)
            out = backend.generate_one(prep, 4)
            payload = {
                "response": out["response"],
                "verdict": parse_mc(out["response"]),
                "inference_s": out["inference_s"],
                "output_tokens": out["output_tokens"],
            }
            conn.execute(
                "INSERT OR REPLACE INTO gate_runs (split, dataset, model, qid, condition, payload, created_at) VALUES (?, 'popqa', ?, ?, ?, ?, ?)",
                (split, model_name, qid, cond, json.dumps(payload, ensure_ascii=False), now_str()),
            )
            conn.commit()
            if idx % 100 == 0 or idx == len(pending):
                elapsed = perf_counter() - t0
                print(f"  {model_name}: {idx}/{len(pending)} ({elapsed:.1f}s)", flush=True)

        del backend
        gc.collect()
        if torch.backends.mps.is_available():
            torch.mps.empty_cache()

    conn.close()
    print(f"\nCompleted. Database saved at {GATE_DB_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
