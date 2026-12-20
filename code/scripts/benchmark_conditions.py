"""Run controlled brightness and contrast stress tests on a held-out KSDD split.

These are simulated image perturbations, not measurements from different
production lines, cameras, or lighting installations.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from PIL import Image, ImageEnhance
from torchvision.transforms import functional as TF

from defectvision.data import category_root
from defectvision.metrics import image_auroc, operating_rates
from defectvision.engine import _predict
from defectvision.models import load_predictor


CONDITIONS = {
    "clean": (1.0, 1.0),
    "dim_0.65": (0.65, 1.0),
    "bright_1.35": (1.35, 1.0),
    "low_contrast_0.70": (1.0, 0.70),
}


def image_tensor(path: Path, size: int, brightness: float, contrast: float,
                 model_name: str) -> torch.Tensor:
    image = Image.open(path).convert("RGB")
    image = ImageEnhance.Brightness(image).enhance(brightness)
    image = ImageEnhance.Contrast(image).enhance(contrast)
    image = image.resize((size, size))
    tensor = TF.to_tensor(image)
    if model_name == "patchcore":
        crop = int(size * (224 / 256))
        top = (size - crop) // 2
        tensor = tensor[:, top : top + crop, top : top + crop]
        mean = torch.tensor([0.485, 0.456, 0.406])[:, None, None]
        std = torch.tensor([0.229, 0.224, 0.225])[:, None, None]
        tensor = (tensor - mean) / std
    return tensor


def scores(model, paths: list[Path], size: int, condition: tuple[float, float],
           device: torch.device, model_name: str) -> np.ndarray:
    output = []
    for path in paths:
        tensor = image_tensor(path, size, *condition, model_name).to(device)
        output.append(_predict(model, tensor)[0])
    return np.asarray(output)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", choices=["patchcore", "efficientad"], default="patchcore")
    parser.add_argument("--category", default="ksdd_fold0")
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("../research_outputs/reports"))
    parser.add_argument("--image-size", type=int, default=256)
    args = parser.parse_args()
    root = category_root(args.data_root, args.category)
    metadata = pd.read_csv(root / "metadata.csv", dtype=str).fillna("")
    validation = metadata[(metadata.split == "validation") & (metadata.label == "normal")]
    validation_paths = [root / item for item in validation.relative_path]
    normals = sorted((root / "test/good").glob("*"))
    defects = sorted((root / "test/defect").glob("*"))
    test_paths = normals + defects
    labels = np.r_[np.zeros(len(normals), dtype=int), np.ones(len(defects), dtype=int)]
    device = torch.device("cpu")
    model = load_predictor(args.model, args.checkpoint, args.image_size).to(device)
    clean_validation = scores(model, validation_paths, args.image_size, CONDITIONS["clean"], device, args.model)
    clean_threshold = float(np.quantile(clean_validation, 0.99))
    results = {}
    for name, factors in CONDITIONS.items():
        val_scores = scores(model, validation_paths, args.image_size, factors, device, args.model)
        test_scores = scores(model, test_paths, args.image_size, factors, device, args.model)
        threshold = float(np.quantile(val_scores, 0.99))
        results[name] = {
            "brightness_factor": factors[0],
            "contrast_factor": factors[1],
            "image_auroc": image_auroc(labels, test_scores),
            "threshold_from_condition_validation_p99": threshold,
            "condition_calibrated_operating_rates": operating_rates(labels, test_scores, threshold),
            "clean_validation_threshold_p99": clean_threshold,
            "fixed_clean_operating_rates": operating_rates(labels, test_scores, clean_threshold),
        }
    payload = {
        "experiment": "simulated_brightness_contrast_stress_test",
        "model": args.model,
        "category": args.category,
        "checkpoint": str(args.checkpoint),
        "image_size": args.image_size,
        "n_validation_normal": len(validation_paths),
        "n_test_normal": len(normals),
        "n_test_defective": len(defects),
        "threshold_rule": "compare condition-specific calibration with fixed clean validation-normal threshold",
        "limitations": "Synthetic PIL brightness/contrast perturbations; not real production-condition domain shift.",
        "device": str(device),
        "conditions": results,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }
    args.output.mkdir(parents=True, exist_ok=True)
    path = args.output / f"{args.model}_{args.category}_conditions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    path.write_text(json.dumps(payload, indent=2))
    print(path)


if __name__ == "__main__":
    main()
