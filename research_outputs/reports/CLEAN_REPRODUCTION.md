# Fresh-environment reproduction record

## Environment

- Python 3.11.15 on Apple M4 Mac. Exact installed versions are in [`code/requirements.lock`](../../code/requirements.lock); machine details are in `CLEAN_ENVIRONMENT.json`.
- Created outside the synced workspace with `uv venv --python /opt/homebrew/bin/python3.11 /tmp/defectvision-repro`, then installed from `code/` using `uv pip install --python /tmp/defectvision-repro/bin/python -r requirements.lock`.
- A first environment inside the synced workspace failed before model inference because PyTorch could not read an installed source file (`OSError: could not get source code`). The temporary local environment imported PyTorch 2.16.0 successfully.

## Checks

| Check | Command or evidence | Result |
|---|---|---|
| Prepared split counts | Count files in `train`, `validation`, `test` for all folds | Fold 0: 174/42/135; fold 1: 173/42/136; fold 2: 179/42/128 |
| Duplicate validator regression | `/tmp/defectvision-repro/bin/python -m unittest discover -s tests -v` from `code/` | 2 tests passed |
| Metadata and reference validation | `/tmp/defectvision-repro/bin/python -m defectvision.cli validate-data --data-root data/raw --skip-hashes` from `code/` | Passed: structure, labels, group separation, mask and image references |
| Full image hash validation | `/tmp/defectvision-repro/bin/python -m defectvision.cli validate-data --data-root /tmp/defectvision-data/raw` | Passed on three regenerated official folds, including duplicate-content checks |
| Independent PatchCore fold-0 fit | `train --model patchcore --category ksdd_fold0 --data-root /tmp/defectvision-data/raw --output /tmp/defectvision-train --image-size 256` | Completed one epoch and coreset selection on MPS; new 199 MB checkpoint SHA-256 `d938c459d86b885c158781510762867d775496aa8153b1904e873d6babaf9457` |
| New PatchCore fold-0 checkpoint benchmark | `benchmark --model patchcore --category ksdd_fold0 --data-root /tmp/defectvision-data/raw --checkpoint /tmp/defectvision-train/patchcore_ksdd_fold0_20261221_114631/weights/model.ckpt --output /tmp/defectvision-bench --image-size 256 --device cpu` | Completed: image AUROC .853, pixel AUROC .844, AUPRO .725, missed defects 3/18 |
| EfficientAD saved-checkpoint benchmark | Fresh environment, original final fold-0 checkpoint, local regenerated data, CPU | Completed: image AUROC .7711, pixel AUROC .7461, AUPRO .5669, missed defects 18/18 |
| Independent EfficientAD training | Fresh environment, local regenerated fold 0, 100 epochs on MPS | In progress; final checkpoint and held-out benchmark pending |

The new PatchCore checkpoint was independently fitted. Its image AUROC differs from the original .858 by .005, pixel AUROC from .851 by .007, and AUPRO from .739 by .015; the missed-defect count is identical. Median CPU latency was 113.1 ms in the new environment versus 99.1 ms previously, so it is not a controlled timing comparison. The new run's [aggregate JSON](patchcore_ksdd_fold0_20261221_115640.json), [per-image scores](patchcore_ksdd_fold0_20261221_115640.scores.jsonl), and [bootstrap interval](patchcore_ksdd_fold0_20261221_115640.scores.bootstrap.json) are saved here. The bootstrap 95% interval for image AUROC is .710–.971, conditional on this fold and training run.

The original EfficientAD final checkpoint was also evaluated independently in the fresh environment. Its image AUROC .7711, pixel AUROC .7461 and AUPRO .5669 agree with the original .7707, .7454 and .5664; the validation-normal p99 threshold again missed all 18 test defects. Its [aggregate JSON](efficientad_ksdd_fold0_20261221_131916.json), [per-image scores](efficientad_ksdd_fold0_20261221_131916.scores.jsonl), and [bootstrap interval](efficientad_ksdd_fold0_20261221_131916.scores.bootstrap.json) are saved here. The bootstrap 95% image-AUROC interval is .652–.878. This inference ran concurrently with the new MPS fit, so its CPU latency must not be compared with the original timing.

The original archive was redownloaded from the [official ViCoS dataset host](https://www2.vicos.si/resources/kolektorsdd/) to local scratch storage after synced-file reads stalled. Its ZIP passed `unzip -t`. All three folds were regenerated with seed 42 and passed the full validator. Fold 1 and 2 metadata files match the workspace byte-for-byte; fold 0 has all the same 351 rows and values in a different row order. No physical edge device or independent factory production batch is available here.

## Input fingerprints

| Input | SHA-256 |
|---|---|
| Fold 0 metadata.csv | `d7a0afc6c198160c1ee7e6fefe0d259ea2c2e16f4f7b3595d6fd4c275c5ab75c` |
| Fold 1 metadata.csv | `4bb41cbdc729a0dd3bd5e12ec4bc927525a06c3fe5fd3f39f3f0a92b25968f7c` |
| Fold 2 metadata.csv | `c9207651f725f45d9a4e933141785179dae7ffd13f4f16440430c1b6ebc58124` |
| `code/requirements.lock` | `b5f7cc7160f1a83f6ed6e9206da6b15e6d232e41f121b981c9da3be89cdbb1b1` |
| Official KolektorSDD.zip archive | `65dc621693418585de9c4467d1340ea7958a6181816f0dc2883a1e8b61f9d4dc` |
| Official training-splits archive | `8ec637bf01be6d97254d9885abea9e5f32eda0387ebc356be24ab6bc0c3b0db2` |
