# KolektorSDD pilot data

The first real-data pilot uses the official ViCoS KolektorSDD release. The authors describe it as images of defective production items provided and annotated by Kolektor Group, captured in a controlled industrial environment. It contains 399 views: 52 visibly defective and 347 without a visible defect. Dataset license: CC BY-NC-SA 4.0; cite Tabernik et al., *Segmentation-Based Deep-Learning Approach for Surface-Defect Detection*, Journal of Intelligent Manufacturing (2019).

The project uses the authors' three non-overlapping product-group folds. Within each fold, whole groups from the official training fold are reserved for validation; the official held-out groups are test only. Defective views from fitting groups are excluded from the normal-only training set. This avoids overlap of a product group between fit and test. A byte-level audit also found 14 repeated normal images across the upstream group folders, including seven exact train/test duplicates in fold 0. The preparation script deduplicates with test, validation, then train priority, preserving held-out test images and excluding overlapping training copies. Fold 0 has 174 train normals, 42 validation normals, and 135 test images (117 normal, 18 defective). The test sets are small, so scores are pilot estimates with substantial sampling uncertainty.

PatchCore has completed a 256-pixel fit and CPU batch-one benchmark on each of the three official folds (seed 42). On fold 0's 135 held-out images, image AUROC is 0.858, pixel AUROC is 0.851, and AUPRO is 0.739. Thresholding at the 99th percentile of validation-normal scores yields a 13.7% false-rejection rate and 16.7% missed-defect rate. Median latency was 99.1 ms per image. The fold 1 and fold 2 results show substantial variation; see [the research findings](../reports/RESEARCH_FINDINGS.md). Checkpoints and source images remain local because they are large and the dataset is non-commercially licensed.

EfficientAD uses the permitted normal training images as its auxiliary ImageFolder for the student penalty. Its official small teacher weights were downloaded and checksum verified. This is an in-domain adaptation of EfficientAD's usual broad auxiliary image source; it is not an exact reproduction with ImageNette. A separate 100-epoch MPS fit completed on each official fold. On fold 0, its 256-pixel CPU benchmark produced image AUROC 0.771, pixel AUROC 0.745, and AUPRO 0.566; at its validation-normal p99 threshold it missed all 18 test defects. The [three-fold comparison](../reports/THREE_FOLD_COMPARISON.md) shows similarly high missed-defect rates on folds 1 and 2. These Mac CPU results are not edge-device measurements.

Recreate each prepared split with:

```bash
python scripts/prepare_ksdd.py --fold 0
python scripts/prepare_ksdd.py --fold 1
python scripts/prepare_ksdd.py --fold 2
```
