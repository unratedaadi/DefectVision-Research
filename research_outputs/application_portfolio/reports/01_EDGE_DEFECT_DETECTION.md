# Project 1 — Edge defect detection: PatchCore versus EfficientAD

**Status:** Implemented comparative pilot; no physical edge evaluation. **Research question:** How do a memory-bank anomaly detector and a teacher–student detector compare on detection, localization, latency, and operating errors when trained on normal industrial images?

## Literature and method

PatchCore uses pretrained features and a coreset memory bank of normal patches; anomaly scores reflect distance to nearby normal features. EfficientAD uses a pretrained teacher, student and autoencoder to produce efficient anomaly maps. The local implementation uses Anomalib 1.2 interfaces; EfficientAD's auxiliary source is in-domain KolektorSDD normal images, so this is not an exact reproduction of the original ImageNette auxiliary-data protocol. References: [PatchCore (CVPR 2022)](https://openaccess.thecvf.com/content/CVPR2022/html/Roth_Towards_Total_Recall_in_Industrial_Anomaly_Detection_CVPR_2022_paper.html), [EfficientAD (WACV 2024)](https://openaccess.thecvf.com/content/WACV2024/html/Batzner_EfficientAD_Accurate_Visual_Anomaly_Detection_at_Millisecond-Level_Latencies_WACV_2024_paper.html), [KolektorSDD](https://www.vicos.si/resources/kolektorsdd/).

## Architecture

```mermaid
flowchart LR
  A[Industrial image] --> B[Resize and normalize]
  B --> C{Detector}
  C --> D[PatchCore backbone and normal patch memory]
  C --> E[EfficientAD teacher, student and autoencoder]
  D --> F[Anomaly map and image score]
  E --> F
  F --> G[Validation-normal p99 threshold]
  G --> H[Flag or accept; localization overlay]
```

## Dataset and experiments

Three official KolektorSDD folds were fit independently at 256 pixels, seed 42. Whole groups were held out; byte-identical duplicate images were removed with test/validation priority. Each fold has 42 normal validation images and 128–136 test images, including 16–18 defects. Thresholds came only from normal validation scores (p99). Both models were scored on the same held-out fold images with batch-one Mac CPU timing. Image AUROC, pixel AUROC and AUPRO at FPR 0.3 measure ranking/localization; false rejection and missed-defect rates measure the fixed operating point. The source JSON files are listed in `../reports/THREE_FOLD_COMPARISON.md` relative to repository root.

## Measured results

| Model | Fold | Image AUROC | Pixel AUROC | AUPRO | Missed defects |
|---|---:|---:|---:|---:|---:|
| PatchCore | 0 | .858 | .851 | .739 | 3/18 |
| PatchCore | 1 | .755 | .794 | .548 | 10/18 |
| PatchCore | 2 | .877 | .875 | .705 | 11/16 |
| EfficientAD | 0 | .771 | .745 | .566 | 18/18 |
| EfficientAD | 1 | .686 | .765 | .557 | 17/18 |
| EfficientAD | 2 | .519 | .774 | .605 | 15/16 |

Fold 0 median Mac CPU latency was 99.1 ms for PatchCore and 113.8 ms for EfficientAD. Timing across folds is not directly comparable because environments differed. PatchCore fold-0 inference at 224/256/320 pixels gave image AUROC .780/.858/.819, respectively; this changes inference resolution without retraining. EfficientAD 224 pixels failed architecturally. Synthetic brightness/contrast edits shifted error rates, especially under a fixed threshold. See [research findings](../../reports/RESEARCH_FINDINGS.md) for complete conditions and artifacts.

## Interpretation and limits

PatchCore ranked anomalies better on this dataset, but even its threshold missed 3–11 defects per fold. EfficientAD missed nearly all defects at the chosen threshold. Only 16–18 positive examples occur per test fold, so rates are imprecise. No repeated-seed uncertainty estimate, real production-shift set, physical edge measurements, or independent clean-machine reproduction is available. These results do not support factory deployment or a novelty claim. A possible original contribution is a rigorously validated calibration and shift protocol for scarce-defect industrial inspection, if developed and shown to outperform credible baselines.
