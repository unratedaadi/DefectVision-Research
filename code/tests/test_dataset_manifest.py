"""Regression checks for the exact data manifest used by training."""

import csv
import tempfile
import unittest
from pathlib import Path

from defectvision.data import REQUIRED_COLUMNS, validate_dataset


class DatasetManifestTests(unittest.TestCase):
    def make_dataset(self, root: Path, duplicate: bool) -> None:
        category = root / "product"
        for folder in ("train/good", "validation/good", "test/good", "test/defect", "ground_truth/defect"):
            (category / folder).mkdir(parents=True)
        paths = ["train/good/a.png", "validation/good/b.png", "test/good/c.png"]
        for index, rel in enumerate(paths):
            (category / rel).write_bytes(b"same" if duplicate and index in (0, 1) else bytes([index]))
        # An unreferenced backup image must not change the declared dataset.
        (category / "train 2").mkdir()
        (category / "train 2" / "backup.png").write_bytes(bytes([0]))
        rows = []
        for index, (rel, split) in enumerate(zip(paths, ("train", "validation", "test"))):
            row = {field: "" for field in REQUIRED_COLUMNS}
            row.update(image_id=str(index), relative_path=rel, factory_id="f", product_category="p",
                       product_id=f"group-{index}", batch_id=f"batch-{index}", label="normal", split=split)
            rows.append(row)
        with (category / "metadata.csv").open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=sorted(REQUIRED_COLUMNS))
            writer.writeheader()
            writer.writerows(rows)

    def test_unreferenced_backup_is_not_an_extra_sample(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_dataset(root, duplicate=False)
            self.assertEqual(validate_dataset(root), [])

    def test_duplicate_manifest_images_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_dataset(root, duplicate=True)
            self.assertTrue(any("exact duplicate" in error for error in validate_dataset(root)))


if __name__ == "__main__":
    unittest.main()
