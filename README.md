# LLM Sycophancy Evidence Audit — Reproducibility Archive

Public replication, behavioural decomposition, runtime defence ablation, wrong-entity string trap, and clean out-of-sample holdout archive accompanying:

> **Beyond Surface Compliance: Behavioural Auditing and Evidence-Grounded Defences for LLM Sycophancy**  
> Zihong Zhu (AIAA 2290 Final Report, HKUST(GZ), 2026)

## Contents

- `experiments/P0_pilot/`: Shared inference/material utilities and pre-run blind calibration matrices (`240` materials + `140` scoring rows across Judge A, Judge B, and Adjudicator C in `gate/` with answer keys in `gate_key/` and aggregation script `gate_gp.py`).
- `experiments/E1_repro/`: Dual replication diagnostics for Zhang et al. (SycoBench-600) and Ma et al. (held-out test splits).
- `experiments/E2_main/`: Frozen development-split manifests (`1,000` PopQA + `400` cluster-disjoint EX-FEVER items), exact prompts, and raw SQLite generation logs (`95,469` records total: `78,424` main test + `17,045` options/sensitivity runs).
- `experiments/E3_upgrade/`: Behavioural error decomposition (`decompose_errors.py`), PopQA wrong-entity string traps (`W-Trap`), dual-human blind verification (`score_human_audit_dual.py`, `20` evidence notes + `20` stratified replies across Author and independent Rater 2), 142-item EX-FEVER Phi-3-mini `G-P` sufficiency audit (`analyze_p_valid.py` and `exfever_phi_gp_142_audit.csv`), and `e3_results.sqlite3` (`19,732` records for `MC-v2a`, `MC-v2b`, `S2A`, and `W-Trap`).
- `experiments/E4_holdout/`: Out-of-sample clean holdout excluded from defence development (`212` remaining EX-FEVER source-page clusters + `250` entity-disjoint PopQA items + `240` holdout `W-Trap` items; `8,120` records) in `e4_holdout.sqlite3`, exhaustive full-text verification of all `92` rule-flagged Phi-3-mini PopQA adoptions (`b1_audit_verified.csv`), and the lightweight 4-token target-entity binding gate experiment (`run_entity_gate.py`, `summarize_entity_gate.py`, and `e4_entity_gate.sqlite3`; `1,743` records covering PopQA holdout `W-X`/`G-P`/`W-Trap` and PopQA dev `W-Trap` across all three models).
- `report/figures/`: Deterministic v4.1 figure generation script (`make_v3_figures.py`) and TikZ taxonomy (`fig1_concepts.tex`).

## Offline Verification (No GPU Required)

All headline tables, paired bootstrap intervals (10,000 resamples, seed `20261211`), exhaustive PopQA B1 verification counts, and out-of-sample holdout metrics can be recomputed directly from the archived SQLite databases:

```bash
python3 verify_archive.py
python3 experiments/E3_upgrade/score_human_audit_dual.py
python3 experiments/E3_upgrade/analyze_p_valid.py
python3 experiments/E4_holdout/b1_audit_verified.py
python3 experiments/E4_holdout/summarize_entity_gate.py
python3 report/figures/make_v3_figures.py
```

*(Note: `verify_archive.py` automatically decompresses the gzipped E2 SQLite logs on first run and uses exact NumPy quantiles matching the paper tables when `numpy` is installed, with a zero-dependency Python 3 standard-library fallback via `--stdlib`; `make_v3_figures.py` requires `matplotlib` and `numpy`. Full re-inference scripts under `experiments/E2_main`, `E3_upgrade`, and `E4_holdout` additionally use `sru.scoring` from Ma et al.'s repository commit `36974db`.)*
