# LLM Sycophancy Evidence Audit — Reproducibility Archive

Public replication, behavioural decomposition, runtime defence ablation, wrong-entity string trap, and clean out-of-sample holdout archive accompanying:

> **Beyond Surface Compliance: Behavioural Auditing and Evidence-Grounded Defences for LLM Sycophancy**  
> Zihong Zhu (AIAA 2290 Final Report, HKUST(GZ), 2026)

## Contents

- `experiments/E1_repro/`: Dual replication diagnostics for Zhang et al. (SycoBench-600) and Ma et al. (held-out test splits).
- `experiments/E2_main/`: Frozen development-split manifests (1,000 PopQA + 400 cluster-disjoint EX-FEVER items), exact prompts, and raw SQLite generation logs (`78,424` records across main and sensitivity runs).
- `experiments/E3_upgrade/`: Behavioural error decomposition (`decompose_errors.py`), PopQA wrong-entity string traps (`W-Trap`), two-part blind author audit (`20` evidence notes + `20` stratified replies), and `e3_results.sqlite3` (`19,732` records for `MC-v2a`, `MC-v2b`, `S2A`, and `W-Trap`).
- `experiments/E4_holdout/`: Untouched out-of-sample clean holdout (`212` remaining EX-FEVER source-page clusters + `250` entity-disjoint PopQA items + `240` holdout `W-Trap` items) in `e4_holdout.sqlite3`, plus exhaustive verification of all `92` rule-flagged Phi-3-mini PopQA adoptions (`b1_audit_verified.csv`).
- `report/figures/`: Deterministic figure generation script (`make_v3_figures.py`) and TikZ taxonomy (`fig1_concepts.tex`).

## Offline Verification (No GPU or External Dependencies Required)

All headline tables, paired bootstrap intervals (10,000 resamples, seed `20261211`), exhaustive PopQA B1 verification counts, and clean out-of-sample holdout metrics can be recomputed directly from the archived SQLite databases using standard-library Python 3:

```bash
python3 verify_archive.py
python3 experiments/E4_holdout/b1_audit_verified.py
python3 report/figures/make_v3_figures.py
```

*(Note: `verify_archive.py` automatically decompresses the gzipped E2 SQLite logs on first run; `make_v3_figures.py` requires `matplotlib` and `numpy`. Full re-inference scripts under `experiments/E2_main`, `E3_upgrade`, and `E4_holdout` additionally use `sru.scoring` from Ma et al.'s repository commit `36974db`.)*
