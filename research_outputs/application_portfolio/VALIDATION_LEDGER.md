# Validation ledger

| Check | Project 1 | Project 5 | Projects 2–4 |
|---|---|---|
| Implementation | Source and CLI present; prior runs support training/evaluation | Private repo has RGB, geometry, early/late fusion code and tests | No matching source found |
| Data/labels | KolektorSDD, official folds; group split and duplicate removal documented; 42 validation normals per fold | Official MVTec 3D-AD Cable Gland and Cookie splits; 331 and 363 pairs and masks validated | No audit possible |
| Permission | KolektorSDD CC BY-NC-SA 4.0 noted | MVTec 3D-AD CC BY-NC-SA 4.0 noted; no factory permission | Unknown |
| Clean environment | Python 3.11 setup documented; fresh full rerun pending | Repo documents clean Python 3.11 `uv` checkout and 12 tests; fresh full rerun here pending | Not possible yet |
| Metrics/baselines | Same-image AUROC, AUPRO, operating errors, CPU latency saved | Four frozen baselines on 108 and 131 test pairs; official map and model-score metrics saved | No measurements |
| Ablation/stress | Resolution and synthetic brightness/contrast; no independent training-resolution ablation | RGB/depth/early/late fusion in two categories; no controlled modality-quality stress test | No measurements |
| Failure cases | Thin defects and texture responses; high missed-defect rates | Fusion failed to improve localization in both categories; image-score AUROC improved only on Cookie; p99 recall varied .011–.505 | No observations |
| Hardware | Mac CPU timing only | No target edge hardware | No edge/cloud hardware |

Project 1 source of measured values: `../reports/THREE_FOLD_COMPARISON.md`, `../reports/RESEARCH_FINDINGS.md`, and dated JSON files in `../reports/`. Reported AUROC is a ranking metric; it does not establish a usable operating point. Fold 0 latency and later folds' latency are from different Python environments. The 224-pixel EfficientAD path is unsupported by this model architecture. Synthetic image edits do not establish robustness to a real camera or batch shift.

Before any application calls all five projects complete: provide each repo and commit, dataset provenance/licence, group-aware split manifest, label audit sample, environment lock, exact run commands and logs, saved predictions, baseline comparison, ablations, confidence intervals or repeated runs, and a truthful demonstration capture. For Project 1 specifically, add an independent clean-machine rerun and physical edge measurements if claiming edge performance.
