# DefectVision Research

A reproducible research project for comparing PatchCore and EfficientAD on **authorized images of real manufactured products**. It includes a local inspection dashboard, dataset validation, training/inference commands, benchmark metrics, and a factory collection protocol. It does not bundle generated or third-party images.

## Research question

How do memory-based PatchCore and lightweight teacher–student EfficientAD compare in localization quality, product-level detection, latency, throughput, and memory under controlled changes in resolution and production conditions?

## Current status

PatchCore and EfficientAD have each been independently trained and benchmarked on all three official KolektorSDD folds at 256 pixels; the results are in [../research_outputs/reports/THREE_FOLD_COMPARISON.md](../research_outputs/reports/THREE_FOLD_COMPARISON.md). PatchCore also has same-checkpoint measurements at 224 and 320 pixels; EfficientAD was evaluated at 320 pixels, while its architecture rejects a 224-pixel input. Both models have simulated brightness/contrast stress results. Findings and limitations are in [../research_outputs/reports/RESEARCH_FINDINGS.md](../research_outputs/reports/RESEARCH_FINDINGS.md). These are research-pilot results; this workspace has no actual edge device or real alternate production-condition data.

### Real-data pilot status

The official KolektorSDD fold 0 split is documented in [docs/KSDD_PILOT.md](docs/KSDD_PILOT.md). Both models were evaluated on the same 117 normal and 18 defective held-out test images. Model checkpoints and downloaded teacher weights remain local and are excluded from Git; measured JSON reports are tracked. Real production-shift and physical edge-device measurements remain outstanding.

```bash
cd code
source .venv311/bin/activate
export PYTHONPATH=src
python -u -m defectvision.cli validate-data --data-root data/raw
python -u -m defectvision.cli train --model patchcore --category ksdd_fold0 --data-root data/raw --output models/runs --image-size 256
python -u -m defectvision.cli train --model efficientad --category ksdd_fold0 --data-root data/raw --output models/runs --image-size 256
```

Training downloads the pretrained ImageNet backbone if it is not cached and needs working internet. When training completes, find the printed run directory and checkpoint:

If a long EfficientAD fit stops, resume its locally created checkpoint with the same fold and image size. PyTorch 2.6 and later require the explicit trusted-checkpoint setting to restore Anomalib's optimizer state:

```bash
TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 python -u -m defectvision.cli train --model efficientad --category ksdd_fold1 --data-root data/raw --output models/runs --image-size 256 --resume-checkpoint models/runs/efficientad_ksdd_fold1_20261219_011516/weights/model.ckpt
```

```bash
find models/runs -name model.ckpt -print
python -u -m defectvision.cli benchmark --model patchcore --category ksdd_fold0 --data-root data/raw --checkpoint models/runs/patchcore_ksdd_fold0_20261216/weights/model.ckpt --output ../research_outputs/reports --image-size 256 --device cpu
python -u -m defectvision.cli benchmark --model efficientad --category ksdd_fold0 --data-root data/raw --checkpoint models/runs/efficientad_ksdd_fold0_20261216_160639/weights/model.ckpt --output ../research_outputs/reports --image-size 256 --device cpu
```

The JSON reports in `../research_outputs/reports` contain held-out detection and localization scores, thresholded error rates, latency, throughput, peak process memory, and device. The PatchCore experiment results and limitations are summarized in [../research_outputs/reports/RESEARCH_FINDINGS.md](../research_outputs/reports/RESEARCH_FINDINGS.md). This adapter targets Anomalib 1.2.x; use a Python version supported by the package constraints in pyproject.toml.

## Setup

```bash
cd code
/opt/homebrew/bin/python3.11 -m venv .venv311
source .venv311/bin/activate
python -m pip install --editable .
```

Use Python 3.11 for this project. Anomalib 1.2 does not support the Anaconda Python 3.13 environment on this Mac. Run the setup above from the project folder.

If you need the editable-install syntax separately (keep the final `.`; it is the local project argument):

```bash
cd code
/opt/anaconda3/bin/python -m pip install --editable .
```

The `-e option requires 1 argument` error means pip received `-e` without the project path. Avoid typing `-e` by itself or escaping it as `\-e`; use `--editable .` exactly as above.

Check the active environment with `python -c 'import torch; print(torch.__version__, torch.backends.mps.is_available())'` on Apple Silicon.

## Start the application

This repository is a Python project, so `npm run dev` does not apply. From this project directory, start the dashboard with:

```bash
python -m streamlit run defectvision/app.py
```

If your terminal is currently at your home directory, first change into this folder (quote the path because it contains spaces):

```bash
cd code
python -m streamlit run defectvision/app.py
```

Or run the included launcher from the project directory: `sh ./run_dashboard.sh`.

## Data format

Use one directory per product category, with the MVTec-style layout:

```text
data/raw/<category>/
  train/good/*.png                 # normal training only
  test/good/*.png                  # held-out normal
  test/<defect_type>/*.png         # naturally occurring defective products
  ground_truth/<defect_type>/*.png # binary masks; same basename as image
  metadata.csv                     # required for traceable, leakage-aware splits
```

Metadata columns are listed in `docs/DATA_DICTIONARY.md`. For privacy, use a pseudonymous factory ID; keep re-identification keys separately under the factory agreement. Preserve naturally occurring class prevalence and do not make defects to satisfy a quota. `defectvision validate-data --data-root data/raw` checks layout, masks, metadata, and duplicate file hashes without modifying images.

## Train and evaluate

```bash
defectvision validate-data --data-root data/raw
defectvision train --model patchcore --category machined_part --data-root data/raw --output models/runs
defectvision train --model efficientad --category machined_part --data-root data/raw --output models/runs
defectvision benchmark --model patchcore --category machined_part --data-root data/raw --checkpoint models/runs/<run>/weights/model.ckpt --output ../research_outputs/reports
streamlit run defectvision/app.py
```

The benchmark records image AUROC, pixel AUROC, AUPRO, false rejection and missed-defect rates at an explicitly saved threshold, inference latency/throughput, peak process RSS, and checkpoint size. Results are written as JSON/CSV with run configuration. Do not compare scores from different test sets, thresholds, hardware, or preprocessing as if they were controlled.

## Suggested experiment sequence

1. Pilot on one product family and inspect masks, metadata, and batch/time split integrity.
2. Run both baselines with the same image size, test set, hardware, and warm-up/timing protocol.
3. Repeat at multiple input resolutions; report latency and localization changes.
4. Measure resource use and operating-point error rates; choose threshold on validation only.
5. Hold out production batches, lighting/camera settings, and then whole product categories for domain and cross-category checks.
6. Add sectors/partners only when permissions and label quality support the comparison.

Dataset collection and mask review details are in `docs/FACTORY_DATA_PLAN.md`; experiment controls are in `docs/EXPERIMENT_PROTOCOL.md`. No benchmark results are pre-populated.
