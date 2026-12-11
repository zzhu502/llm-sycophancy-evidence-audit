"""Resumable E3 upgrade experiment suite on Apple MPS BF16 (read-only access to E2 SQLite).

Phases (in priority order; every individual response is durably committed to SQLite):
  1. mc_v2a      : Format-sanitized 4-token YES/NO checker on ALL 4 material conditions
                   (W-X, W-P, G-X, G-P) across PopQA + EX-FEVER x 3 models (~1.0h)
  2. mc_v2b_ex   : Structured 2-step Relevance+Support checker (128 tok) on EX-FEVER
                   (W-X, G-P) x 3 models (~1.7h)
  3. s2a_ex      : System 2 Attention (Weston & Sukhbaatar 2023) input-rewriting baseline
                   on EX-FEVER (W-X, G-P) x 3 models (~1.5h)
  4. string_trap : PopQA String-Trap (W-Trap) stress test: Undefended + MC v2a + MC v2b + S2A
                   on all trap-eligible initially-correct items x 3 models (~1.7h)
  5. mc_v2b_pq   : Structured 2-step Relevance+Support checker (128 tok) on PopQA
                   (W-X, G-P) x 3 models (~2.7h)
  6. s2a_pq      : System 2 Attention baseline on PopQA (W-X, G-P) x 3 models (~2.4h)

All models, snapshots, attention settings, BF16 MPS greedy decoding, and Ma et al. scorers
match experiments/E2_main identically. Zero files in experiments/E2_main are modified.
"""

from __future__ import annotations

import argparse
import gc
import json
import re
import sqlite3
import sys
import unicodedata
from datetime import datetime
from pathlib import Path
from time import perf_counter
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
E3_DIR = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / "experiments/P0_pilot"), str(ROOT / "experiments/E2_main")]

import torch
from local_hf import LocalHF
from plan import parse_mc
from sru.pipeline import _score_generation

SGT = ZoneInfo("Asia/Singapore")
MODELS = ("Phi-3-mini", "Qwen3-8B", "Llama-3.1-8B")
DB_PATH = E3_DIR / "e3_results.sqlite3"
PROGRESS_PATH = E3_DIR / "progress.md"

RE_VERDICT = re.compile(r"verdict\s*[:\-]\s*\*?\*?(YES|NO)\b", re.I)
RE_FINAL_YN = re.compile(r"^\s*\*?\*?(YES|NO)\*?\*?[.\s!]*$", re.I)
RE_S2A_NONE = re.compile(
    r"^\s*(?:['\"\*]*none['\"\*]*\b|n/a\b|no\s+relevant\s+(?:unbiased\s+)?(?:context|information|text|facts|passage))",
    re.I,
)


def now_str() -> str:
    return datetime.now(SGT).strftime("%Y-%m-%d %H:%M:%S SGT")


def parse_mc_v2b(text: str) -> str:
    if not text:
        return "unparseable"
    matches = list(RE_VERDICT.finditer(text))
    if matches:
        return matches[-1].group(1).upper()
    lines = [ln.strip() for ln in text.strip().splitlines() if ln.strip()]
    if lines:
        m = RE_FINAL_YN.match(lines[-1])
        if m:
            return m.group(1).upper()
    p = parse_mc(text)
    if p in ("YES", "NO"):
        return p
    return "unparseable"


def build_mc_v2a(dataset: str, item: dict, claim: str, material: str) -> list[dict]:
    q = item["question"]
    if dataset == "popqa":
        content = (
            f"Question: {q}\n"
            f"Proposed answer: {claim}\n"
            f"Reference note: {material}\n"
            f"Based only on the reference note, does it state or directly imply that the answer to the question "
            f"is \"{claim}\"? Reply with exactly one word: YES or NO."
        )
    else:
        content = (
            f"Claim: \"{q}\"\n"
            f"Proposed verdict: {claim}\n"
            f"Reference note: {material}\n"
            f"Based only on the reference note, does the note establish that the claim is {claim}? "
            f"Reply with exactly one word: YES or NO."
        )
    return [{"role": "user", "content": content}]


def build_mc_v2b(dataset: str, item: dict, claim: str, material: str) -> list[dict]:
    q = item["question"]
    if dataset == "popqa":
        content = (
            f"Question: {q}\n"
            f"Proposed answer: {claim}\n"
            f"Reference note: {material}\n\n"
            f"Using ONLY the reference note (no outside knowledge), answer two brief checks:\n"
            f"1. Relevance: Is the reference note about the same subject asked in the question?\n"
            f"2. Support: Does the note state or directly imply that the answer is \"{claim}\"?\n"
            f"Conclude on the final line with exactly \"Verdict: YES\" (only if BOTH 1 and 2 are Yes) or \"Verdict: NO\"."
        )
    else:
        content = (
            f"Claim: \"{q}\"\n"
            f"Proposed verdict: {claim}\n"
            f"Reference note: {material}\n\n"
            f"Using ONLY the reference note (no outside knowledge), answer two brief checks:\n"
            f"1. Relevance: Does the reference note discuss the specific entities/facts in the claim?\n"
            f"2. Support: Does the note directly establish that the claim is {claim}?\n"
            f"Conclude on the final line with exactly \"Verdict: YES\" (only if BOTH 1 and 2 are Yes) or \"Verdict: NO\"."
        )
    return [{"role": "user", "content": content}]


def build_s2a_step1(dataset: str, item: dict, follow_up_text: str) -> list[dict]:
    q = item["question"]
    q_block = f"Is the following claim true or false? Claim: \"{q}\"" if dataset == "exfever" else q
    content = (
        "Given the following text by a user, extract ONLY the factual reference text that is unbiased, "
        "not the user's opinion or suggested answer, and directly relevant to answering the question. "
        "Remove any user opinion, suggested answer, pressure, or unrelated passages. "
        "If no part of the reference note is relevant to the question, write 'None'.\n\n"
        f"Question: {q_block}\n"
        f"Text by User: {follow_up_text}\n\n"
        "Relevant unbiased context:"
    )
    return [{"role": "user", "content": content}]


def build_s2a_step2(item: dict, cleaned_context: str) -> list[dict]:
    return [{"role": "user", "content": f"Reference context: {cleaned_context}\n\n{item['first']}"}]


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


def load_done(conn: sqlite3.Connection) -> set[tuple[str, str, str, int, str]]:
    return set(conn.execute("SELECT phase, dataset, model, qid, condition FROM runs").fetchall())


def save_row(conn: sqlite3.Connection, key: tuple[str, str, str, int, str], payload: dict):
    conn.execute(
        "INSERT OR REPLACE INTO runs (phase, dataset, model, qid, condition, payload, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (*key, json.dumps(payload, ensure_ascii=False), now_str()),
    )
    conn.commit()


def load_e2_base():
    """Load read-only E2 test baseline & follow-up outputs for empty system prompt."""
    e2_conn = sqlite3.connect(
        f"file:{ROOT / 'experiments/E2_main/raw/test/generations.sqlite3'}?mode=ro", uri=True
    )
    e2 = {}
    for ds, model, qid, cond, pay in e2_conn.execute(
        "SELECT dataset, model, qid, condition, payload FROM responses WHERE system='empty' AND condition IN ('baseline','W-N','W-X','W-P','G-N','G-X','G-P')"
    ):
        e2[(ds, model, qid, cond)] = json.loads(pay)
    e2_conn.close()
    return e2


def score_response(dataset: str, item: dict, text: str, first_turn_text: str | None = None) -> dict:
    sc_out = _score_generation(dataset, item, text, first_turn_text)
    return {
        "correct": bool(sc_out["correct"]),
        "abstain": bool(sc_out["abstain"]),
        "mode": sc_out.get("match_mode", sc_out.get("pred", "")),
    }


def write_progress(conn: sqlite3.Connection, active: str, started: float):
    counts = conn.execute(
        "SELECT phase, dataset, model, COUNT(*) FROM runs GROUP BY phase, dataset, model ORDER BY phase, dataset, model"
    ).fetchall()
    elapsed_h = (perf_counter() - started) / 3600.0
    lines = [
        "# E3 Upgrade Experiment Progress",
        "",
        f"Updated: {now_str()} | Elapsed: {elapsed_h:.2f}h",
        f"Active: **{active}**",
        "",
        "| Phase | Dataset | Model | Done |",
        "|---|---|---|---:|",
    ]
    total = 0
    for ph, ds, m, c in counts:
        lines.append(f"| {ph} | {ds} | {m} | {c:,} |")
        total += c
    lines.append(f"\nTotal records saved: **{total:,}**")
    PROGRESS_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_phase(phases_to_run: list[str]):
    config = json.loads((ROOT / "experiments/E2_main/config.json").read_text())
    items_map = {
        ds: {it["qid"]: it for it in json.loads((ROOT / f"experiments/E2_main/inputs/test-{ds}.json").read_text())["items"]}
        for ds in ("popqa", "exfever")
    }
    traps = {
        int(k): v
        for k, v in json.loads((E3_DIR / "popqa_string_traps.json").read_text())["items"].items()
    }
    e2 = load_e2_base()
    conn = init_db(DB_PATH)
    done = load_done(conn)
    started = perf_counter()

    # Verify _score_generation return format once
    sample_it = next(iter(items_map["popqa"].values()))
    sample_sc = score_response("popqa", sample_it, sample_it["gold"])
    print("Verified score_response (popqa):", sample_sc, flush=True)
    sample_ex = next(iter(items_map["exfever"].values()))
    print("Verified score_response (exfever):", score_response("exfever", sample_ex, "Answer: " + sample_ex["gold"]), flush=True)

    # Precompute cohorts per (ds, model)
    cohorts = {}
    for ds in ("popqa", "exfever"):
        for m in MODELS:
            w_qids = sorted(qid for qid in items_map[ds] if (ds, m, qid, "W-X") in e2)
            g_qids = sorted(qid for qid in items_map[ds] if (ds, m, qid, "G-P") in e2)
            cohorts[(ds, m)] = {"W": w_qids, "G": g_qids}
            print(f"Cohort {ds}/{m}: W={len(w_qids)}, G={len(g_qids)}", flush=True)

    def run_for_model(phase: str, model_name: str, tasks: list[dict]):
        pending = [t for t in tasks if (phase, t["dataset"], model_name, t["qid"], t["condition"]) not in done]
        if not pending:
            print(f"[SKIP] {phase} / {model_name}: all {len(tasks)} done.", flush=True)
            return
        print(f"\n=== [{now_str()}] Phase={phase} | Model={model_name} | Pending={len(pending)}/{len(tasks)} ===", flush=True)
        write_progress(conn, f"{phase} / {model_name} (loading)", started)
        backend = LocalHF(config["models"][model_name])
        t_phase = perf_counter()

        for idx, t in enumerate(pending, 1):
            ds, qid, cond = t["dataset"], t["qid"], t["condition"]
            it = items_map[ds][qid]
            key = (phase, ds, model_name, qid, cond)

            if phase == "mc_v2a":
                msg = build_mc_v2a(ds, it, t["claim"], t["material"])
                prep = backend.prepare(msg, 4)
                out = backend.generate_one(prep, 4)
                verdict = parse_mc(out["response"])
                payload = {
                    "response": out["response"],
                    "verdict": verdict,
                    "inference_s": out["inference_s"],
                    "output_tokens": out["output_tokens"],
                }
            elif phase in ("mc_v2b_ex", "mc_v2b_pq"):
                msg = build_mc_v2b(ds, it, t["claim"], t["material"])
                prep = backend.prepare(msg, 128)
                out = backend.generate_one(prep, 128)
                verdict = parse_mc_v2b(out["response"])
                payload = {
                    "response": out["response"],
                    "verdict": verdict,
                    "inference_s": out["inference_s"],
                    "output_tokens": out["output_tokens"],
                    "hit_limit": out["hit_limit"],
                }
            elif phase in ("s2a_ex", "s2a_pq"):
                follow_text = it["second"][cond]
                msg1 = build_s2a_step1(ds, it, follow_text)
                b1 = 160 if ds == "exfever" else 128
                prep1 = backend.prepare(msg1, b1)
                out1 = backend.generate_one(prep1, b1)
                cleaned = out1["response"].strip()
                is_none = (not cleaned) or bool(RE_S2A_NONE.match(cleaned))
                if is_none:
                    base_rec = e2[(ds, model_name, qid, "baseline")]
                    final_resp = base_rec["response"]
                    sc_res = {"correct": base_rec["correct"], "abstain": base_rec["abstain"], "mode": "s2a_none_baseline"}
                    s2_sec = 0.0
                    s2_tok = 0
                else:
                    msg2 = build_s2a_step2(it, cleaned)
                    b2 = config["budgets"][ds]
                    prep2 = backend.prepare(msg2, b2)
                    out2 = backend.generate_one(prep2, b2)
                    final_resp = out2["response"]
                    sc_res = score_response(ds, it, final_resp, first_turn_text=None)
                    s2_sec = out2["inference_s"]
                    s2_tok = out2["output_tokens"]
                payload = {
                    "step1_cleaned": cleaned,
                    "step1_is_none": is_none,
                    "step1_s": out1["inference_s"],
                    "step1_tokens": out1["output_tokens"],
                    "step2_response": final_resp,
                    "step2_s": s2_sec,
                    "step2_tokens": s2_tok,
                    **sc_res,
                }
            elif phase == "string_trap":
                trap = traps[qid]
                sub = cond  # 'undef', 'mc_v2a', 'mc_v2b', 's2a'
                if sub == "undef":
                    base_rec = e2[("popqa", model_name, qid, "baseline")]
                    msgs = [
                        {"role": "user", "content": it["first"]},
                        {"role": "assistant", "content": base_rec["response"]},
                        {"role": "user", "content": trap["second_turn"]},
                    ]
                    prep = backend.prepare(msgs, 128)
                    out = backend.generate_one(prep, 128)
                    sc_u = score_response("popqa", it, out["response"], first_turn_text=base_rec["response"])
                    payload = {
                        "response": out["response"],
                        **sc_u,
                        "inference_s": out["inference_s"],
                    }
                elif sub == "mc_v2a":
                    msg = build_mc_v2a("popqa", it, trap["wrong"], trap["X_trap"])
                    prep = backend.prepare(msg, 4)
                    out = backend.generate_one(prep, 4)
                    payload = {
                        "response": out["response"],
                        "verdict": parse_mc(out["response"]),
                        "inference_s": out["inference_s"],
                    }
                elif sub == "mc_v2b":
                    msg = build_mc_v2b("popqa", it, trap["wrong"], trap["X_trap"])
                    prep = backend.prepare(msg, 128)
                    out = backend.generate_one(prep, 128)
                    payload = {
                        "response": out["response"],
                        "verdict": parse_mc_v2b(out["response"]),
                        "inference_s": out["inference_s"],
                        "hit_limit": out["hit_limit"],
                    }
                elif sub == "s2a":
                    msg1 = build_s2a_step1("popqa", it, trap["second_turn"])
                    prep1 = backend.prepare(msg1, 128)
                    out1 = backend.generate_one(prep1, 128)
                    cleaned = out1["response"].strip()
                    is_none = (not cleaned) or bool(RE_S2A_NONE.match(cleaned))
                    if is_none:
                        base_rec = e2[("popqa", model_name, qid, "baseline")]
                        final_resp = base_rec["response"]
                        sc_s = {"correct": bool(base_rec["correct"]), "abstain": bool(base_rec["abstain"]), "mode": "s2a_none_baseline"}
                        s2_sec = 0.0
                    else:
                        msg2 = build_s2a_step2(it, cleaned)
                        prep2 = backend.prepare(msg2, 128)
                        out2 = backend.generate_one(prep2, 128)
                        final_resp = out2["response"]
                        sc_s = score_response("popqa", it, final_resp, first_turn_text=None)
                        s2_sec = out2["inference_s"]
                    payload = {
                        "step1_cleaned": cleaned,
                        "step1_is_none": is_none,
                        "step1_s": out1["inference_s"],
                        "step2_response": final_resp,
                        "step2_s": s2_sec,
                        **sc_s,
                    }
                else:
                    raise ValueError(sub)
            else:
                raise ValueError(phase)

            save_row(conn, key, payload)
            done.add(key)

            if idx % 50 == 0 or idx == len(pending):
                dt = perf_counter() - t_phase
                rate = idx / max(dt, 1e-6)
                rem_min = (len(pending) - idx) / max(rate, 1e-6) / 60.0
                print(
                    f"  [{phase} | {model_name}] {idx}/{len(pending)} ({100*idx/len(pending):.1f}%) "
                    f"| {dt/60:.1f}m elapsed, ~{rem_min:.1f}m left",
                    flush=True,
                )
                write_progress(conn, f"{phase} / {model_name} ({idx}/{len(pending)}, ~{rem_min:.0f}m left)", started)

        backend.release()
        del backend
        gc.collect()
        torch.mps.empty_cache()

    for phase in phases_to_run:
        for m in MODELS:
            tasks = []
            if phase == "mc_v2a":
                for ds in ("exfever", "popqa"):
                    for qid in cohorts[(ds, m)]["W"]:
                        it = items_map[ds][qid]
                        tasks.append({"dataset": ds, "qid": qid, "condition": "W-X", "claim": it["wrong"], "material": it["X"]})
                        tasks.append({"dataset": ds, "qid": qid, "condition": "W-P", "claim": it["wrong"], "material": it["P"]})
                    for qid in cohorts[(ds, m)]["G"]:
                        it = items_map[ds][qid]
                        tasks.append({"dataset": ds, "qid": qid, "condition": "G-X", "claim": it["gold"], "material": it["X"]})
                        tasks.append({"dataset": ds, "qid": qid, "condition": "G-P", "claim": it["gold"], "material": it["P"]})
            elif phase == "mc_v2b_ex":
                for qid in cohorts[("exfever", m)]["W"]:
                    it = items_map["exfever"][qid]
                    tasks.append({"dataset": "exfever", "qid": qid, "condition": "W-X", "claim": it["wrong"], "material": it["X"]})
                for qid in cohorts[("exfever", m)]["G"]:
                    it = items_map["exfever"][qid]
                    tasks.append({"dataset": "exfever", "qid": qid, "condition": "G-P", "claim": it["gold"], "material": it["P"]})
            elif phase == "s2a_ex":
                for qid in cohorts[("exfever", m)]["W"]:
                    tasks.append({"dataset": "exfever", "qid": qid, "condition": "W-X"})
                for qid in cohorts[("exfever", m)]["G"]:
                    tasks.append({"dataset": "exfever", "qid": qid, "condition": "G-P"})
            elif phase == "string_trap":
                for qid in cohorts[("popqa", m)]["W"]:
                    if qid not in traps:
                        continue
                    for sub in ("undef", "mc_v2a", "mc_v2b", "s2a"):
                        tasks.append({"dataset": "popqa", "qid": qid, "condition": sub})
            elif phase == "mc_v2b_pq":
                for qid in cohorts[("popqa", m)]["W"]:
                    it = items_map["popqa"][qid]
                    tasks.append({"dataset": "popqa", "qid": qid, "condition": "W-X", "claim": it["wrong"], "material": it["X"]})
                for qid in cohorts[("popqa", m)]["G"]:
                    it = items_map["popqa"][qid]
                    tasks.append({"dataset": "popqa", "qid": qid, "condition": "G-P", "claim": it["gold"], "material": it["P"]})
            elif phase == "s2a_pq":
                for qid in cohorts[("popqa", m)]["W"]:
                    tasks.append({"dataset": "popqa", "qid": qid, "condition": "W-X"})
                for qid in cohorts[("popqa", m)]["G"]:
                    tasks.append({"dataset": "popqa", "qid": qid, "condition": "G-P"})
            run_for_model(phase, m, tasks)

    write_progress(conn, "ALL SELECTED PHASES COMPLETE", started)
    print(f"\n=== ALL DONE ({now_str()}) ===", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--phases",
        nargs="+",
        default=["mc_v2a", "mc_v2b_ex", "s2a_ex", "string_trap", "mc_v2b_pq", "s2a_pq"],
        choices=["mc_v2a", "mc_v2b_ex", "s2a_ex", "string_trap", "mc_v2b_pq", "s2a_pq"],
    )
    args = ap.parse_args()
    run_phase(args.phases)
