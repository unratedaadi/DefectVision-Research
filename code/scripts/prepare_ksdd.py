"""Prepare an author-provided KolektorSDD fold for this project."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import pickle
import random
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset-zip", type=Path, default=Path("data/raw/KolektorSDD.zip"))
    parser.add_argument("--splits-zip", type=Path, default=Path("data/raw/KolektorSDD-training-splits.zip"))
    parser.add_argument("--fold", type=int, default=0)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    with zipfile.ZipFile(args.splits_zip) as zf:
        train_folds, test_folds, _all_groups = pickle.loads(zf.read("split.pyb"), encoding="latin1")
    if not 0 <= args.fold < len(train_folds):
        parser.error(f"--fold must be between 0 and {len(train_folds) - 1}")
    if args.output is None:
        args.output = Path(f"data/raw/ksdd_fold{args.fold}")
    train_groups, test_groups = set(train_folds[args.fold]), set(test_folds[args.fold])
    rng = random.Random(args.seed)
    validation_groups = set(rng.sample(sorted(train_groups), max(1, round(len(train_groups) * .18))))
    fit_groups = train_groups - validation_groups
    rows: list[dict[str, str]] = []
    seen_hashes: set[str] = set()
    dropped_duplicates = 0

    def save_image(zf: zipfile.ZipFile, image_name: str, image_bytes: bytes, mask_name: str,
                   split: str, label: str, group: str) -> None:
        image_id = f"{group}_{Path(image_name).stem}"
        image_rel = Path(split) / ("good" if label == "normal" else "defect") / f"{image_id}.jpg"
        image_path = args.output / image_rel
        image_path.parent.mkdir(parents=True, exist_ok=True)
        image_path.write_bytes(image_bytes)
        mask_rel = ""
        if label == "defective":
            mask_rel = str(Path("ground_truth") / "defect" / f"{image_id}.png")
            mask_path = args.output / mask_rel
            mask_path.parent.mkdir(parents=True, exist_ok=True)
            mask = Image.open(io.BytesIO(zf.read(mask_name))).convert("L")
            mask = Image.fromarray(np.where(np.asarray(mask) > 0, 255, 0).astype(np.uint8))
            mask.save(mask_path)
        rows.append({
            "image_id": image_id, "relative_path": image_rel.as_posix(), "factory_id": "KSDD",
            "product_category": "industrial_surface", "product_id": group, "batch_id": group,
            "capture_time": "", "label": label, "defect_type": "surface_defect" if label == "defective" else "",
            "mask_path": mask_rel, "camera_id": "KSDD_camera", "lighting_id": "KSDD_controlled",
            "review_status": "verified", "annotator_id": "KSDD_authors",
            "split": split,
        })

    with zipfile.ZipFile(args.dataset_zip) as zf:
        names = zf.namelist()
        candidates = []
        for image_name in sorted(n for n in names if n.lower().endswith(".jpg")):
            group = image_name.split("/")[0]
            mask_name = f"{group}/{Path(image_name).stem}_label.bmp"
            mask = Image.open(io.BytesIO(zf.read(mask_name))).convert("L")
            label = "defective" if np.asarray(mask).max() > 0 else "normal"
            if group in test_groups:
                split = "test"
            elif group in validation_groups:
                if label == "defective":
                    continue
                split = "validation"
            else:
                # Defective views from the training products are retained in the raw source
                # archive but excluded from one-class fitting.
                if label == "defective":
                    continue
                split = "train"
            candidates.append((split, image_name, mask_name, label, group))
        # Process test images first so a duplicate in another group cannot
        # replace a held-out view with a training or validation copy.
        priority = {"test": 0, "validation": 1, "train": 2}
        for split, image_name, mask_name, label, group in sorted(
            candidates, key=lambda item: (priority[item[0]], item[1])
        ):
            image_bytes = zf.read(image_name)
            image_hash = hashlib.sha256(image_bytes).hexdigest()
            if image_hash in seen_hashes:
                dropped_duplicates += 1
                continue
            seen_hashes.add(image_hash)
            save_image(zf, image_name, image_bytes, mask_name, split, label, group)

    fieldnames = list(rows[0])
    with (args.output / "metadata.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader(); writer.writerows(rows)
    counts = {}
    for row in rows:
        key = (row["split"], row["label"])
        counts[key] = counts.get(key, 0) + 1
    print(f"Prepared fold {args.fold} with {len(fit_groups)} fit groups, {len(validation_groups)} validation groups, "
          f"{len(test_groups)} held-out test groups")
    print(f"Excluded {dropped_duplicates} exact duplicate image copies across splits")
    for key, value in sorted(counts.items()):
        print(f"{key[0]:10} {key[1]:10} {value}")
    print(f"Output: {args.output}")


if __name__ == "__main__":
    main()
