# Research presentation — 12-slide source deck

1. **Title:** Reliable industrial AI under scarce labels and changing conditions. Aaditya Jain; research internship enquiry; date to confirm.
2. **Problem:** rare defects, asymmetric errors, shifting cameras and constrained compute.
3. **Research map:** five connected work packages; two measured pilots, three proposed directions.
4. **Pilot method:** KolektorSDD official folds; group holdout; duplicate removal; PatchCore versus EfficientAD; p99 normal-validation thresholds.
5. **Architecture:** embed Project 1 Mermaid diagram from `reports/01_EDGE_DEFECT_DETECTION.md`.
6. **Measured results:** show the six-row three-fold table; distinguish image/pixel AUROC and AUPRO from thresholded errors.
7. **Failure analysis:** PatchCore missed 3/18, 10/18 and 11/16 defects; EfficientAD 18/18, 17/18, 15/16. Explain small positive sets and calibration instability.
8. **Sensitivity:** inference resolution and deterministic brightness/contrast; label as synthetic, not factory shift.
9. **Proposed few-shot + continual learning:** support-set and guarded-update architecture diagrams; no results yet.
10. **Edge-cloud proposal + multimodal pilot:** routing and fusion diagrams; compare Cable Gland and Cookie. Late fusion improved Cookie image-score AUROC but did not beat RGB localization AU-PRO in either category. No hardware or machine-sensor results yet.
11. **Flagship publication gate:** original method/protocol, independent site or dataset, strong baselines, uncertainty, reproducibility.
12. **Fit and questions:** tailor to the named faculty member and recent paper; ask about a feasible internship question, available data and hardware.

Speaker note: Never say five completed industrial studies. Separate measured findings, hypotheses and implementation plans verbally and visually.
