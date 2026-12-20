# DefectVision research findings

## Dataset and protocol

The primary comparison uses the official KolektorSDD fold 0 with product groups held out by split. After removing 14 byte-identical duplicate images across groups, the prepared set contains 174 normal training images, 42 normal validation images, and 135 held-out images (117 normal, 18 defective). PatchCore was also trained and scored on the other two official folds. Each small test set makes these pilot estimates uncertain. The dataset is licensed CC BY-NC-SA 4.0; review its terms before redistributing images or derived artifacts.

## PatchCore

One PatchCore checkpoint was trained at 256 input size with seed 42. All reported evaluations use that same checkpoint and held-out images; the 224 and 320 runs change inference resolution only, so they are a resolution sensitivity study rather than independently trained models. Operating thresholds use the 99th percentile of normal validation scores at each resolution.

| Inference size | Image AUROC | Pixel AUROC | AUPRO (max FPR 0.3) | Median latency | Batch-one throughput | Missed defects |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 224 | 0.780 | 0.825 | 0.670 | 82.2 ms | 11.86 images/s | 44.4% |
| 256 | 0.858 | 0.851 | 0.739 | 99.1 ms | 9.34 images/s | 16.7% |
| 320 | 0.819 | 0.843 | 0.698 | 137.4 ms | 6.42 images/s | 27.8% |

The 256 setting had the strongest detection and localization scores in this small sweep; 224 was fastest. The 320 setting cost more latency without improving these metrics. Thresholded error rates use only 18 defects and are unstable.

The local qualitative panel at reports/patchcore_localization.png compares masks and heatmap overlays for the three lowest-scoring and three highest-scoring defective test images. Several low-score examples have thin defects while the heatmap also responds to broad surface texture; interpret the aggregate pixel metrics with that visual behavior in mind. The image is not tracked because it contains imagery derived from the licensed dataset; regenerate it from the local data with the visualization script.

### PatchCore across the three official folds

Each fold uses a separately trained 256-pixel checkpoint, whole product groups for validation and test, and the normal-validation p99 threshold. Exact duplicate images are removed with test, validation, then train priority. The later fold fits used the same seed and model settings in an isolated Python 3.11 environment. Their CPU timing environment differs from the original fold 0 run, so this table focuses on detection and localization.

| Fold | Train normal | Validation normal | Test normal / defect | Image AUROC | Pixel AUROC | AUPRO | False rejection | Missed defects |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 174 | 42 | 117 / 18 | 0.858 | 0.851 | 0.739 | 13.7% | 16.7% (3/18) |
| 1 | 173 | 42 | 118 / 18 | 0.755 | 0.794 | 0.548 | 2.5% | 55.6% (10/18) |
| 2 | 179 | 42 | 112 / 16 | 0.877 | 0.875 | 0.705 | 0% | 68.8% (11/16) |

Image AUROC ranges from 0.755 to 0.877 across folds. The ranking metrics and p99 operating point do not move together: fold 2 ranks defects well but misses most of them at its validation-calibrated threshold. The 42 normal validation images per fold are too few to treat p99 as a stable deployment threshold.

## Simulated illumination and contrast stress test

The same checkpoint was evaluated after deterministic PIL brightness/contrast changes. Each condition gets a threshold from its own transformed normal validation data at the 99th percentile. This measures sensitivity to synthetic image changes; it does not substitute for images from another camera, lighting setup, or production batch.

The table below fixes the operating threshold at the clean validation-normal p99 value to show sensitivity without recalibration.

| Condition | Image AUROC | False rejection at clean threshold | Missed defects at clean threshold |
| --- | ---: | ---: | ---: |
| Clean | 0.858 | 13.7% | 16.7% |
| Brightness 0.65 | 0.841 | 8.5% | 27.8% |
| Brightness 1.35 | 0.817 | 38.5% | 16.7% |
| Contrast 0.70 | 0.854 | 6.8% | 38.9% |

Condition-specific recalibration rates are included in the JSON report. Brightness changes shifted the trade-off between false rejects and missed defects; these synthetic results are not evidence of real factory domain generalization.

The same synthetic conditions were applied to EfficientAD's final 256-pixel checkpoint, with the same 42 validation normals and 135 test images. The table also holds the clean validation threshold fixed:

| Condition | Image AUROC | False rejection at clean threshold | Missed defects at clean threshold |
| --- | ---: | ---: | ---: |
| Clean | 0.771 | 1.7% | 100% |
| Brightness 0.65 | 0.657 | 8.5% | 94.4% |
| Brightness 1.35 | 0.602 | 83.8% | 11.1% |
| Contrast 0.70 | 0.750 | 0.9% | 100% |

With a threshold recalibrated to each condition's normal validation images, EfficientAD missed all 18 defects under every condition. The bright condition's lower missed-defect rate at the fixed clean threshold came with false rejection of 83.8% of normal images. This is not a usable operating point. These are deterministic image edits, not measured factory shifts.

## EfficientAD and edge evaluation status

EfficientAD completed 100 epochs at 256 pixels (seed 42) on MPS, using the 174 allowed KSDD normal training images as its auxiliary source. Its official small teacher weights were checksum verified. This in-domain auxiliary source differs from ImageNette, so this is not an exact ImageNette reproduction.

Both final 256-pixel checkpoints were evaluated on the same 135 held-out images using CPU batch-one inference and validation-normal p99 thresholds:

| Model | Image AUROC | Pixel AUROC | AUPRO (max FPR 0.3) | False rejection | Missed defects | Median latency | Throughput | Checkpoint |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PatchCore | 0.858 | 0.851 | 0.739 | 13.7% | 16.7% | 99.1 ms | 10.00 images/s | 199.5 MB |
| EfficientAD | 0.771 | 0.745 | 0.566 | 1.7% | 100% | 113.8 ms | 8.81 images/s | 71.7 MB |

At this operating threshold, EfficientAD missed all 18 defects. Its ranking AUROC is above chance, but it did not achieve a usable thresholded operating point in this pilot. The p99 threshold is estimated from only 42 validation normals, so calibration is coarse; the result still means this checkpoint is not ready for production. Mac CPU timing is a development-machine measurement, not edge-device performance. No Jetson or other edge platform is available in this workspace.

## Remaining evaluation scope

EfficientAD's saved 256-pixel checkpoint was also evaluated at 320 pixels on the same 135 held-out images. A fresh 256-pixel run in the same local Python 3.11 environment provides a timing reference for that sensitivity comparison. Both runs used CPU and validation-normal p99 thresholds; they did not retrain the model. The fresh 256-pixel ranking scores agree with the earlier baseline to within 0.001, while latency differs across the two environments, so use the paired timings below for the resolution comparison.

| EfficientAD inference size | Image AUROC | Pixel AUROC | AUPRO (max FPR 0.3) | Median CPU latency | Missed defects |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 256 | 0.771 | 0.746 | 0.567 | 82.0 ms | 100% |
| 320 | 0.766 | 0.772 | 0.592 | 128.9 ms | 100% |

The 224-pixel EfficientAD attempt failed at the first validation image: its autoencoder's 8×8 convolution received a 7×7 feature map. That input size is unsupported by this checkpoint's architecture. At 320 pixels, localization scores rose slightly while image detection stayed similar and median latency increased by about 57%. Neither size produced a usable p99 operating point.

The synthetic illumination test covers both models on fold 0. Both models have now been independently trained and benchmarked on all three official folds; the complete table is in [THREE_FOLD_COMPARISON.md](THREE_FOLD_COMPARISON.md). Across those folds, PatchCore image AUROC ranges from 0.755 to 0.877 and EfficientAD from 0.519 to 0.771. At the reported validation p99 thresholds, EfficientAD misses at least 93.8% of defects in every fold. These operating points do not support factory deployment. Real production-batch or camera-shift evaluation and physical edge-device evaluation still require data and hardware that are not present here.

## Artifacts

- `patchcore_ksdd_fold0_20261216_192623.json`: corrected 256 PatchCore baseline metrics.
- `patchcore_ksdd_fold1_20261219_010958.json` and `patchcore_ksdd_fold2_20261219_011502.json`: independent 256-pixel PatchCore fits and held-out fold results.
- `patchcore_ksdd_fold0_20261216_192652.json` and `patchcore_ksdd_fold0_20261216_192731.json`: 224 and 320 inference-resolution metrics.
- `patchcore_ksdd_fold0_conditions_20261216_192900.json`: simulated brightness/contrast metrics with fixed and recalibrated thresholds.
- `efficientad_ksdd_fold0_conditions_20261219_111313.json`: matching EfficientAD synthetic brightness/contrast metrics.
- `efficientad_ksdd_fold0_20261216_191412.json`: final EfficientAD benchmark metrics.
- `efficientad_ksdd_fold1_20261219_132740.json` and `efficientad_ksdd_fold2_20261219_162617.json`: final 100-epoch EfficientAD cross-fold benchmark metrics.
- `efficientad_ksdd_fold0_20261219_005814.json` and `efficientad_ksdd_fold0_20261219_005742.json`: paired 256 and 320 EfficientAD CPU resolution measurements. The temporary local dataset copy had the same metadata checksum as `data/raw/ksdd_fold0`.
- scripts/visualize_localization.py: regenerate the local qualitative ground-truth and localization-map comparison.
- `models/runs/patchcore_ksdd_fold0_20261216/weights/model.ckpt`: local checkpoint; large model weights are excluded from Git.
- `models/runs/efficientad_ksdd_fold0_20261216_160639/weights/model.ckpt`: local 100-epoch checkpoint; large model weights are excluded from Git.
- `models/runs/efficientad_ksdd_fold1_20261219_011516/weights/model_final.ckpt` and `models/runs/efficientad_ksdd_fold2_20261219_132745/weights/model.ckpt`: local final cross-fold EfficientAD checkpoints.
- `efficientad_fold1_training_progress.png`: complete 100-epoch fold 1 training-loss curve, including the checkpoint-resume boundary.
- `scripts/benchmark_conditions.py`: reproducible synthetic condition evaluation.
