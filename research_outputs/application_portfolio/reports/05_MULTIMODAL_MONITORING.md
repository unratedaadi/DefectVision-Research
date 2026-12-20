# Project 5 — Multimodal industrial monitoring

**Status: public-dataset RGB/3D pilot implemented in a private repository; machine-sensor and factory studies proposed.** Research question: do aligned RGB, 3D and machine-sensor streams detect defects that RGB alone misses, especially under lighting changes?

## Literature and method

[MVTec 3D-AD](https://www.mvtec.com/company/research/datasets/mvtec-3d-ad) supplies RGB and 3D industrial anomaly data. The proposed system encodes each modality separately, aligns observations by item and time, estimates modality quality, and fuses scores with a missing-modality fallback. The research contribution would require demonstrating complementary information under controlled modality ablations and real sensor quality changes.

## Architecture

```mermaid
flowchart LR
A[RGB] --> D[Visual encoder]
B[Depth or point cloud] --> E[Geometry encoder]
C[Machine sensors] --> F[Time-series encoder]
D --> G[Quality-aware fusion]
E --> G
F --> G
G --> H[Anomaly score and explanation]
```

## Measured RGB/3D pilot

The [private research repository](https://github.com/unratedaadi/Multimodal-Industrial-Monitoring) documents a 19–20 December 2026 run on the official MVTec 3D-AD `cable_gland` category: 223 normal training pairs, 23 normal validation pairs, and 108 test pairs (87 defective). It validates 331 aligned RGB/XYZ pairs and masks. RGB PatchCore, median-Z geometry, equal-weight late fusion, and Isolation Forest early fusion used normal training data. Score scales and p99 thresholds used validation normals. The tracked result JSON and MVTec evaluator v2.0 outputs report:

| Method | Model-score image AUROC | Official map-max image AUROC | Official AU-PRO, FPR .3 | Test recall at p99 |
|---|---:|---:|---:|---:|
| RGB PatchCore | .6951 | .6891 | .8011 | .023 |
| Geometry | .5501 | .5074 | .5824 | .011 |
| Late fusion | .6344 | .5670 | .7649 | .023 |
| Early fusion | .6853 | .5939 | .5532 | .046 |

The two AUROC columns use different score definitions. RGB was strongest on both model-score AUROC and official AU-PRO. No fusion gain is claimed. The repo's `docs/mvtec3d_cable_gland_experiment.md` and `results/mvtec3d_cable_gland.json` contain the protocol, hashes and run artifacts.

The same frozen four methods were then evaluated on the official `cookie` category: 210 normal training, 22 normal validation and 131 test pairs (103 defective). All 363 RGB/XYZ pairs and masks passed local validation. Its archive SHA-256 is `43ba4677564df2544dd822e0c21b013faf795d4fc33ba8f9e19071ed712e047a`; its trained PatchCore checkpoint SHA-256 is `4f1924c5066caf317231b76814ba3f0cf5723b89050daa4a81b36b2c911e6d30`.

| Method | Model-score image AUROC | Official map-max image AUROC | Official AU-PRO, FPR .3 | Test recall at p99 |
|---|---:|---:|---:|---:|
| RGB PatchCore | .6387 | .6685 | **.8370** | .194 |
| Geometry | .7403 | .5853 | .5287 | .388 |
| Late fusion | **.7902** | .6099 | .6391 | .505 |
| Early fusion | .4449 | .4840 | .5800 | .330 |

Late fusion improved the model-score image AUROC on Cookie, but RGB remained best for official localization. Together the two categories show task-dependent effects, not a consistent multimodal gain. Exact values and protocol are in `docs/mvtec3d_cookie_experiment.md` and `results/mvtec3d_cookie.json` of the multimodal repository.

## Next experiment plan

Audit item IDs, timestamps, calibration, missingness, masks and modality permissions. Compare RGB-only, 3D-only, sensor-only, early fusion, late fusion and quality-aware fusion with matched splits. Report image AUROC, localization AUPRO where masks exist, false reject/miss rates, calibration and cost. Ablate misalignment, missing sensors, lighting and noisy depth. Use site/batch holdouts and review failures by defect type.

## Results and limits

No synchronized RGB/3D/machine-sensor factory dataset or permission is available. Two public categories do not establish factory or broad cross-category generalization; geometry assumes consistent pose and uses only Z. No physical edge result exists. The two category runs and official evaluator outputs were checked in the multimodal repository, but an independent clean-machine replication is still pending.
