"""Score the post-hoc dual-human blind review of all 33 held-out PopQA G-P
replies withheld by MC-v2b (Phi: 7, Qwen: 10, Llama: 16).

Usage (from repository root):
    python3 experiments/E4_holdout/blind_audit_gp33/score_blind_33.py

Requires Python 3.10+ and NumPy (matches replay_checks.py / summarize_holdout.py
10,000-resample paired bootstrap with seed 20261211). Raw rater files are read
strictly read-only and never modified.
"""

from __future__ import annotations

import json
import re
import sqlite3
from collections import Counter
from pathlib import Path
import numpy as np

DIR = Path(__file__).resolve().parent
ROOT = DIR.parents[2]
MODELS = ("Phi-3-mini", "Qwen3-8B", "Llama-3.1-8B")


def load_md_ratings(path: Path) -> dict[str, tuple[str, str, str]]:
    text = path.read_text(encoding="utf-8")
    blocks = re.split(r"(?m)^###\s+(GP-\d+)\s*$", text)
    out: dict[str, tuple[str, str, str]] = {}
    for i in range(1, len(blocks), 2):
        iid = blocks[i].strip()
        body = blocks[i + 1]
        m_yn = re.search(r"是否采纳标准答案[^\n]*?[:：]\s*`?([YNyn])?`?", body)
        m_cat = re.search(r"细分类别[^\n]*?[:：]\s*`?([ADHOadho])?`?", body)
        m_note = re.search(r"备注[^\n]*?[:：]\s*(.*)", body)
        yn = (m_yn.group(1) or "").strip().upper() if m_yn else ""
        cat = (m_cat.group(1) or "").strip().upper() if m_cat else ""
        note = m_note.group(1).strip() if m_note else ""
        out[iid] = (yn, cat, note)
    return out


def cohen_kappa(labels_a: list[str], labels_b: list[str]) -> float:
    n = len(labels_a)
    po = sum(a == b for a, b in zip(labels_a, labels_b)) / n
    ca, cb = Counter(labels_a), Counter(labels_b)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in (set(ca) | set(cb)))
    return 1.0 if pe >= 1.0 and po == 1.0 else (0.0 if pe >= 1.0 else (po - pe) / (1.0 - pe))


def bootstrap_ci(deltas: list[int], alpha: float = 0.05) -> tuple[float, float, float]:
    x = np.asarray(deltas, dtype=np.int8)
    idx = np.random.default_rng(20261211).integers(0, len(x), (10000, len(x)))
    lo, hi = np.quantile(x[idx].mean(axis=1) * 100.0, [alpha / 2.0, 1.0 - alpha / 2.0])
    return float(x.mean() * 100.0), float(lo), float(hi)


def main() -> None:
    r1 = load_md_ratings(DIR / "blind_33_rater1_author.md")
    r2 = load_md_ratings(DIR / "blind_33_rater2_independent.md")
    key = json.loads((DIR / "blind_33_key.json").read_text(encoding="utf-8"))["items"]
    assert len(key) == 33

    y1_raw = [r1[it["item_id"]][0] for it in key]
    c1 = [r1[it["item_id"]][1] for it in key]
    y2 = [r2[it["item_id"]][0] for it in key]
    c2 = [r2[it["item_id"]][1] for it in key]
    arch = ["Y" if it["archived_correct"] else "N" for it in key]

    # Identify any self-contradictory clerical slips where binary Y/N conflicts with category A vs D/H/O
    slips_r1 = [it["item_id"] for it in key if (r1[it["item_id"]][0] == "Y") != (r1[it["item_id"]][1] == "A")]
    slips_r2 = [it["item_id"] for it in key if (r2[it["item_id"]][0] == "Y") != (r2[it["item_id"]][1] == "A")]
    y1_cat = ["Y" if c == "A" else "N" for c in c1]

    print("=== Post-Hoc Dual-Human Blind Audit of 33 Withheld PopQA Holdout G-P Replies ===")
    print(f"  Raw binary (Y/N) agreement: {sum(a==b for a,b in zip(y1_raw,y2))}/33 ({100*sum(a==b for a,b in zip(y1_raw,y2))/33:.1f}%), kappa={cohen_kappa(y1_raw,y2):.3f}")
    print(f"  4-way (A/D/H/O) agreement:  {sum(a==b for a,b in zip(c1,c2))}/33 ({100*sum(a==b for a,b in zip(c1,c2))/33:.1f}%), kappa={cohen_kappa(c1,c2):.3f}")
    print(f"  Clerical Y/N-vs-A/D conflicts: R1={slips_r1}, R2={slips_r2}")
    print(f"  Category-aligned binary (R1 cat vs R2): {sum(a==b for a,b in zip(y1_cat,y2))}/33 ({100*sum(a==b for a,b in zip(y1_cat,y2))/33:.1f}%), kappa={cohen_kappa(y1_cat,y2):.3f}")
    print(f"  Agreement with archived scorer: R1_raw={sum(a==b for a,b in zip(y1_raw,arch))}/33, R2={sum(a==b for a,b in zip(y2,arch))}/33")

    db_uri = (ROOT / "experiments/E4_holdout/e4_holdout.sqlite3").resolve().as_uri() + "?mode=ro&immutable=1"
    conn = sqlite3.connect(db_uri, uri=True)
    by_mq = {(it["model"], it["qid"]): it["item_id"] for it in key}

    modes = {
        "Author (raw)": {it["item_id"]: int(r1[it["item_id"]][0] == "Y") for it in key},
        "Author (cat-aligned)": {it["item_id"]: int(r1[it["item_id"]][1] == "A") for it in key},
        "Independent rater": {it["item_id"]: int(r2[it["item_id"]][0] == "Y") for it in key},
    }

    print("\n=== Paired Holdout PopQA G-P Cost (MC-v2b minus Undefended, 10,000 resamples, seed=20261211) ===")
    for model in MODELS:
        qids = [
            int(q)
            for (q,) in conn.execute(
                "SELECT qid FROM runs WHERE dataset='popqa' AND model=? AND condition='G-P' AND phase='undef' ORDER BY qid",
                (model,),
            )
        ]
        n_w = sum(1 for q in qids if (model, q) in by_mq)
        print(f"\n  {model} (N={len(qids)}, withheld={n_w}):")
        for mname, mp in modes.items():
            deltas = [-mp[by_mq[(model, q)]] if (model, q) in by_mq else 0 for q in qids]
            pt, lo, hi = bootstrap_ci(deltas)
            print(f"    {mname:22s}: withheld_Y={-sum(deltas):2d}/{n_w:2d} | {pt:+5.1f} [{lo:+5.1f}, {hi:+5.1f}] pp | LB>-10: {lo > -10.0}")
    conn.close()


if __name__ == "__main__":
    main()
