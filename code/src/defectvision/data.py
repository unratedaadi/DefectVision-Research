from __future__ import annotations

import hashlib
from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = {
    "image_id", "relative_path", "factory_id", "product_category", "product_id",
    "batch_id", "capture_time", "label", "defect_type", "mask_path", "camera_id",
    "lighting_id", "review_status", "annotator_id", "split",
}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}


def validate_dataset(root: Path, check_hashes: bool = True) -> list[str]:
    """Return validation errors; does not alter source data."""
    errors: list[str] = []
    if not root.exists():
        return [f"Data root does not exist: {root}"]
    # Ignore download/archive staging folders (for example ``visa_download``)
    # while still reporting malformed category folders that contain the
    # expected image layout but are missing metadata.
    categories = [
        p for p in root.iterdir()
        if p.is_dir() and not p.name.startswith(".")
        and ((p / "metadata.csv").is_file() or (p / "train/good").is_dir())
    ]
    if not categories:
        return [f"No category directories found under {root}"]
    for category in categories:
        for rel in ("train/good", "test/good"):
            if not (category / rel).is_dir():
                errors.append(f"{category.name}: missing {rel}")
        meta_path = category / "metadata.csv"
        if not meta_path.is_file():
            errors.append(f"{category.name}: missing metadata.csv")
            continue
        try:
            df = pd.read_csv(meta_path, dtype=str).fillna("")
        except Exception as exc:
            errors.append(f"{category.name}: cannot read metadata.csv ({exc})")
            continue
        missing_cols = REQUIRED_COLUMNS - set(df.columns)
        if missing_cols:
            errors.append(f"{category.name}: missing metadata columns: {', '.join(sorted(missing_cols))}")
            continue
        if df.image_id.duplicated().any():
            errors.append(f"{category.name}: duplicate image_id values")
        if not set(df.label).issubset({"normal", "defective"}):
            errors.append(f"{category.name}: label must be normal or defective")
        if not set(df.split).issubset({"train", "validation", "test"}):
            errors.append(f"{category.name}: split must be train, validation, or test")
        if {"split", "product_id"}.issubset(df.columns):
            split_groups = {split: set(df.loc[df.split == split, "product_id"]) for split in ("train", "validation", "test")}
            for left, right in (("train", "validation"), ("train", "test"), ("validation", "test")):
                if overlap := split_groups[left] & split_groups[right]:
                    errors.append(f"{category.name}: product groups overlap between {left} and {right}")
        if ((df.split != "test") & (df.label == "defective")).any():
            errors.append(f"{category.name}: defective images must not be in train or validation")
        for row in df.itertuples(index=False):
            image = category / row.relative_path
            if not image.is_file():
                errors.append(f"{category.name}: missing image {row.relative_path}")
            elif image.suffix.lower() not in IMAGE_EXTS:
                errors.append(f"{category.name}: unsupported image type {row.relative_path}")
            if row.label == "defective" and row.review_status not in {"verified", "adjudicated"}:
                errors.append(f"{category.name}: defective image {row.image_id} is not reviewed")
            if row.label == "defective" and not row.mask_path:
                errors.append(f"{category.name}: defective image {row.image_id} has no ground-truth mask")
            if row.mask_path:
                mask = category / row.mask_path
                if not mask.is_file():
                    errors.append(f"{category.name}: missing mask {row.mask_path}")
        # Check the manifest used by training and evaluation. Local backup folders
        # may sit beside a prepared fold and are not part of that dataset.
        if check_hashes:
            hashes: dict[str, str] = {}
            for relative_path in df.relative_path:
                file = category / relative_path
                if not file.is_file() or file.suffix.lower() not in IMAGE_EXTS:
                    continue  # Already reported above.
                digest = hashlib.sha256(file.read_bytes()).hexdigest()
                if digest in hashes:
                    errors.append(f"{category.name}: exact duplicate images {hashes[digest]} and {file}")
                else:
                    hashes[digest] = str(file)
    return errors


def category_root(data_root: Path, category: str) -> Path:
    path = data_root / category
    if not path.is_dir():
        raise FileNotFoundError(f"Category not found: {path}")
    return path
