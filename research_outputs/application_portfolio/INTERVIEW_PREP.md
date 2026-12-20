# Research interview preparation

## Two-minute explanation

My verified work compares normal-only PatchCore and EfficientAD on three official KolektorSDD folds. Both models were trained separately per fold and tested on the same held-out images; thresholds were selected from normal validation images only. PatchCore ranked defects better, but its p99 operating points still missed 3/18, 10/18 and 11/16 defects. EfficientAD missed nearly all defects. A second RGB/3D pilot on MVTec 3D-AD cable_gland found that simple fusion underperformed RGB alone. These negative results motivate research on calibration, limited defect labels, shift, compute-aware routing and reliable multimodal fusion. They do not demonstrate factory readiness.

## Questions to rehearse

1. **Why AUROC and missed-defect rate differ:** AUROC evaluates ranking over all thresholds; a p99 normal-validation threshold picks one operating point. Explain class imbalance and only 42 validation normals per KolektorSDD fold.
2. **PatchCore mathematics:** patch features, nearest-neighbor distance to a normal coreset, image aggregation, and consequences of memory size and resolution.
3. **EfficientAD mathematics:** teacher–student discrepancy, autoencoder branch, auxiliary-data assumptions, and why the local normal-image auxiliary source differs from the paper protocol.
4. **AUPRO:** connected defect regions, overlap versus false-positive rate, integration to 0.3; distinguish it from pixel AUROC.
5. **Leakage control:** official folds, whole product groups where documented, exact duplicate removal, validation-only thresholds, and no test-tuned support selection.
6. **Multimodal negative result:** RGB official AU-PRO .8011 versus late fusion .7649 and early fusion .5532 on one cable-gland category. Discuss weak Z geometry reference, pose registration and score calibration.
7. **Next experiment:** predeclare an original hypothesis, datasets/sites, baselines, ablations, repeated seeds and risk limit. Explain what evidence would falsify the claim.
8. **Deployment:** specify actual edge device, batch-one p95 end-to-end latency, power, privacy, safe fallback and human review. Current Mac timings are not edge measurements.

Have the exact JSON result, commit and data licence available during the interview. Do not claim four or five completed studies, publications, factory data or physical edge tests.
