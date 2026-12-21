# Uncertainty at the reported operating threshold

Computed from the six tracked JSON benchmarks, without retraining or changing thresholds. Intervals are Wilson score intervals for binomial proportions. They describe sampling uncertainty conditional on these held-out images; they do not account for batch/site shift or training randomness.

| Model | Fold | Missed defects | False rejects | Image AUROC |
|---|---:|---|---|---:|
| PatchCore | 0 | 3/18 (16.7%; 95% Wilson CI 5.8–39.2%) | 16/117 (13.7%; 95% Wilson CI 8.6–21.1%) | 0.858 |
| PatchCore | 1 | 10/18 (55.6%; 95% Wilson CI 33.7–75.4%) | 3/118 (2.5%; 95% Wilson CI 0.9–7.2%) | 0.755 |
| PatchCore | 2 | 11/16 (68.8%; 95% Wilson CI 44.4–85.8%) | 0/112 (0.0%; 95% Wilson CI 0.0–3.3%) | 0.877 |
| EfficientAD | 0 | 18/18 (100.0%; 95% Wilson CI 82.4–100.0%) | 2/117 (1.7%; 95% Wilson CI 0.5–6.0%) | 0.771 |
| EfficientAD | 1 | 17/18 (94.4%; 95% Wilson CI 74.2–99.0%) | 1/118 (0.8%; 95% Wilson CI 0.1–4.6%) | 0.686 |
| EfficientAD | 2 | 15/16 (93.8%; 95% Wilson CI 71.7–98.9%) | 3/112 (2.7%; 95% Wilson CI 0.9–7.6%) | 0.519 |

AUROC confidence intervals cannot be reconstructed from these aggregate JSON values; per-image predictions or a fresh evaluation are required. The same physical products can appear in different official folds, so fold counts must not be pooled as independent observations. The p99 threshold uses only 42 normal validation images per fold, which adds calibration uncertainty not shown in these intervals.

Regenerate with `python scripts/analyze_uncertainty.py` from `code/`.
