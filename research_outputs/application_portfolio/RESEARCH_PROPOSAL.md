# Reliable industrial anomaly detection under scarce labels and changing conditions

## Motivation and question

Industrial inspection has asymmetric costs: a missed defect can be more serious than a false reject, while defect labels are scarce and cameras, product batches and network conditions change. The current KolektorSDD pilot shows why image AUROC alone is insufficient: PatchCore reaches .755–.877 image AUROC across three folds but misses 3/18, 10/18 and 11/16 defects at validation-normal p99 thresholds. EfficientAD misses nearly every defect at those thresholds. The proposed research asks: **How can an anomaly inspection system keep a predeclared missed-defect risk under control when labels, compute, modalities and operating conditions change?**

## Work packages

1. **Measurement foundation:** reproduce PatchCore and EfficientAD in a clean environment; audit image/label provenance, masks and group splits; publish saved predictions, uncertainty intervals and a threshold protocol. No edge claim until physical hardware is tested.
2. **Data-efficient detection:** combine a normal-feature memory with a few reviewed defect examples. Compare 0/1/2/5/10-shot regimes and hold out unseen defect types.
3. **Selective edge-cloud routing:** calibrate edge uncertainty and route ambiguous cases under p95 latency, bandwidth, privacy and missed-defect constraints. Evaluate offline fallback.
4. **Guarded adaptation:** update only after drift and contamination checks; compare replay and regularization against static and naive-update baselines on chronological batches.
5. **Multimodal sensing:** align RGB, geometry and machine signals; estimate modality reliability; quantify gains and failures under missing or degraded modalities.

## Experimental design

Freeze train/validation/test and product/batch/site groups before model selection. Report image AUROC, pixel AUPRO where masks exist, recall at a prespecified false-reject budget, calibration, p50/p95 end-to-end latency, energy and bytes sent. Report per-site and per-defect results, bootstrap confidence intervals and repeated seeds/support draws. Keep all thresholds on validation data and retain test predictions for audit. Run each ablation with matched encoders, data and compute. Include negative results and explicit license/consent records. A real production deployment needs an external camera/batch holdout and human safety review.

## Expected contribution and publication gate

The initial artifact is a transparent comparative pilot. A flagship paper requires one independently validated original method or evaluation protocol that improves a predeclared safety/efficiency trade-off on at least two suitable datasets or sites, with strong baselines, uncertainty and open reproducibility artifacts. Projects without this evidence remain future-work directions. The proposal connects computer vision, selective inference, continual learning and multimodal sensing around a single industrial reliability question.

## References

- Roth et al., [PatchCore](https://openaccess.thecvf.com/content/CVPR2022/html/Roth_Towards_Total_Recall_in_Industrial_Anomaly_Detection_CVPR_2022_paper.html), CVPR 2022.
- Batzner et al., [EfficientAD](https://openaccess.thecvf.com/content/WACV2024/html/Batzner_EfficientAD_Accurate_Visual_Anomaly_Detection_at_Millisecond-Level_Latencies_WACV_2024_paper.html), WACV 2024.
- Bergmann et al., [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad).
- [MVTec 3D-AD](https://www.mvtec.com/company/research/datasets/mvtec-3d-ad).
