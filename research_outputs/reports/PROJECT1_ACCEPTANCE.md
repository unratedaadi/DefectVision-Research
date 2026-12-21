# Project 1 acceptance record

Reviewed against the requested checklist. The public repository is a research reproduction with measured pilot results. **The fair comparison is evidenced; a clean independent rerun and a physical edge-device test have not been completed.**

| Requirement | Evidence in this repository | Current verdict |
|---|---|---|
| PatchCore training/inference | `code/src/defectvision/{models,engine,cli}.py`; six fold/resolution JSON reports; new fold-0 clean fit and CPU benchmark in `CLEAN_REPRODUCTION.md` | Independent fold-0 clean rerun completed; folds 1–2 rerun pending |
| EfficientAD independent training/inference | Same pipeline with separate model selection and checkpoints; three fold JSON reports; 100-epoch fold-1 training progress image local to this workspace | Demonstrated by saved runs; exact original auxiliary-data protocol differs |
| Industrial dataset | Official KolektorSDD archives, preparation script, documented fold manifests in `code/data/raw/ksdd_fold{0,1,2}`; three folds regenerated from verified official ZIPs in local scratch and passed full validator | Documented and content-validated; dataset license is CC BY-NC-SA 4.0 |
| Pixel anomaly maps | Benchmark pixel AUROC/AUPRO; `code/scripts/visualize_localization.py`; local `patchcore_localization.png` | Demonstrated locally; licensed imagery excluded from Git |
| Same-test model comparison | `THREE_FOLD_COMPARISON.md` and listed JSON reports | Yes, same held-out images and validation rule per fold |
| Edge optimization | Batch-one Mac CPU latency; 224/256/320 inference-resolution sensitivity where supported | Development-machine proxy only; no physical edge device or power measurement |
| Performance | Image AUROC, pixel AUROC, AUPRO (max FPR .3), false rejection and missed-defect rates in JSON and summaries | Measured; small positive sets limit precision |
| Efficiency | Latency, throughput, peak process RSS, checkpoint bytes in benchmark JSON | Measured on Mac; fold-0 timing environment differs from later folds |
| Robustness | Inference resolution and deterministic brightness/contrast perturbations | Partial; no real production lighting, new camera, or product-family shift |
| Reproducibility | `code/README.md`, `code/pyproject.toml`, `code/requirements.lock`, preparation/benchmark scripts, run hashes and per-image scores | Fresh fold-0 PatchCore fit/evaluation complete; full three-fold two-model rerun pending |

## Measured comparison at 256 pixels

| Model | Fold | Image AUROC | Pixel AUROC | AUPRO | Missed defects |
|---|---:|---:|---:|---:|---:|
| PatchCore | 0 | .858 | .851 | .739 | 3/18 |
| PatchCore | 1 | .755 | .794 | .548 | 10/18 |
| PatchCore | 2 | .877 | .875 | .705 | 11/16 |
| EfficientAD | 0 | .771 | .745 | .566 | 18/18 |
| EfficientAD | 1 | .686 | .765 | .557 | 17/18 |
| EfficientAD | 2 | .519 | .774 | .605 | 15/16 |

Both models were trained separately per official fold with seed 42 and evaluated on that fold's held-out images. The operating threshold was the p99 normal-validation score. This comparison shows a measurable accuracy/efficiency trade-off and a serious operating-point failure. Neither model passes a factory defect gate at these thresholds. A model with a good ranking metric can still reject the wrong products at a specific threshold.

## Reproduction commands

From `code/`, create a Python 3.11 environment and install `python -m pip install --editable .`. Download and prepare the official KolektorSDD archives according to `code/README.md` and `code/docs/KSDD_PILOT.md`, then run `python -m defectvision.cli validate-data --data-root data/raw`. Train each model separately on each fold using the CLI training command in `code/README.md`. Benchmark on the same CPU and held-out fold with `--output ../research_outputs/reports`. Save stdout/stderr and environment versions with each rerun. Do not select a checkpoint or threshold from test labels.

## Remaining pass conditions

1. Rebuild a fresh Python 3.11 environment from a locked dependency set and independently retrain both models on all three folds; compare generated JSON to the saved reports within a declared tolerance.
2. Preserve a machine-readable log of package versions, commands, seeds, checkpoint hashes, data-manifest hashes, and benchmark outputs for that rerun.
3. Measure p50/p95 end-to-end latency, memory and power on a named target edge device if the title continues to claim *edge-based* performance.
4. Obtain permitted alternate product/batch/camera/lighting data for genuine shift and product-variation evaluation. Synthetic brightness and contrast are a sensitivity check only.
5. Repeat or bootstrap the small defect sets and report uncertainty around operating errors. Revise calibration if an operational claim is intended.

**Decision:** The reproduced comparison and measured pilot are substantial, and a fresh fold-0 PatchCore run closely matched the saved result. The full acceptance condition is not yet met because an independent EfficientAD rerun, complete cross-fold rerun, and real edge/production variation evidence are absent.
