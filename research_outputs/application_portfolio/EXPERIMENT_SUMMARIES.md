# Five experiment and result summaries

## 1. Edge defect detection — measured

Three official KolektorSDD folds; separate 256-pixel fits; 42 validation normals per fold; 16–18 defective test images. PatchCore image AUROC: .858, .755, .877. EfficientAD: .771, .686, .519. At validation-normal p99, PatchCore missed 3/18, 10/18, 11/16; EfficientAD missed 18/18, 17/18, 15/16. The result supports a comparative pilot and exposes unsafe operating points. [Full report](reports/01_EDGE_DEFECT_DETECTION.md).

## 2. Few-shot anomaly detection — protocol ready, experiment pending

Planned support budgets: 0, 1, 2, 5, 10 verified defects per class. Baselines: normal-only memory, defect prototype, supervised fine-tuning. Hold out product groups and unseen defect types; repeat support draws; measure AUROC, AUPRO and miss rate at a fixed false-reject budget. **No measured result.** [Full report](reports/02_FEW_SHOT_ANOMALY.md).

## 3. Adaptive edge-cloud inference — protocol ready, experiment pending

Planned baselines: edge-only, cloud-only, fixed cascade, adaptive router. Test bandwidth and outages; measure p95 total latency, bytes, cost, coverage and missed defects. Requires actual hardware, network traces and permission to transmit images. **No measured result.** [Full report](reports/03_EDGE_CLOUD.md).

## 4. Continual learning — protocol ready, experiment pending

Planned baselines: static model, naive fine-tuning, replay, regularization. Evaluate chronological batch holdouts, old-condition retention, contamination and rollback. Requires timestamped production data or a documented proxy sequence. **No measured result.** [Full report](reports/04_CONTINUAL_LEARNING.md).

## 5. Multimodal monitoring — measured RGB/3D pilot

MVTec 3D-AD cable_gland: 223 normal train, 23 normal validation, 108 test pairs. RGB PatchCore official AU-PRO .8011; depth .5824; late fusion .7649; early fusion .5532. Fusion did not improve on RGB. P99 recall was .011–.046 across methods. Machine-sensor integration and factory validation remain unmeasured. [Full report](reports/05_MULTIMODAL_MONITORING.md).
