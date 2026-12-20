# Three-fold KolektorSDD comparison

Both models were fit separately on each official KolektorSDD fold at 256 pixels (seed 42). Each fold reserves whole product groups for validation and test; exact duplicate images are removed before training. Operating thresholds are the 99th percentile of that fold's 42 normal validation scores. The table uses CPU batch-one inference. Fold 0 and later folds ran in different Python environments, so their latency measurements are not directly comparable.

| Model | Fold | Test normal / defect | Image AUROC | Pixel AUROC | AUPRO (max FPR 0.3) | False rejection | Missed defects | Median CPU latency |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PatchCore | 0 | 117 / 18 | 0.858 | 0.851 | 0.739 | 13.7% | 16.7% | 99.1 ms |
| PatchCore | 1 | 118 / 18 | 0.755 | 0.794 | 0.548 | 2.5% | 55.6% | 66.7 ms |
| PatchCore | 2 | 112 / 16 | 0.877 | 0.875 | 0.705 | 0.0% | 68.8% | 67.9 ms |
| EfficientAD | 0 | 117 / 18 | 0.771 | 0.745 | 0.566 | 1.7% | 100.0% | 113.8 ms |
| EfficientAD | 1 | 118 / 18 | 0.686 | 0.765 | 0.557 | 0.8% | 94.4% | 141.6 ms |
| EfficientAD | 2 | 112 / 16 | 0.519 | 0.774 | 0.605 | 2.7% | 93.8% | 150.4 ms |

PatchCore image AUROC ranges from 0.755 to 0.877, while EfficientAD ranges from 0.519 to 0.771. Thresholded missed-defect rates remain high across folds, especially for EfficientAD. Only 16–18 defective images appear in each test fold, so these rates are imprecise. These results do not support factory deployment at the reported operating thresholds.

## Source reports

- `patchcore_ksdd_fold0_20261216_192623.json`
- `patchcore_ksdd_fold1_20261219_010958.json`
- `patchcore_ksdd_fold2_20261219_011502.json`
- `efficientad_ksdd_fold0_20261216_191412.json`
- `efficientad_ksdd_fold1_20261219_132740.json`
- `efficientad_ksdd_fold2_20261219_162617.json`

See [RESEARCH_FINDINGS.md](RESEARCH_FINDINGS.md) for the resolution and synthetic illumination experiments. Real production-shift and physical edge-device evaluation require external data and hardware.
