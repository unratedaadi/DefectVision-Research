"""Create qualitative ground-truth and PatchCore heatmap comparisons."""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import torch
from PIL import Image, ImageDraw

from defectvision.engine import _load_image, _predict
from defectvision.models import load_predictor


def heat_color(values: np.ndarray) -> Image.Image:
    low, high = np.quantile(values, [0.01, 0.99])
    scaled = np.clip((values - low) / max(float(high - low), 1e-8), 0, 1)
    red = np.clip(1.5 - np.abs(4 * scaled - 3), 0, 1)
    green = np.clip(1.5 - np.abs(4 * scaled - 2), 0, 1)
    blue = np.clip(1.5 - np.abs(4 * scaled - 1), 0, 1)
    return Image.fromarray((np.stack([red, green, blue], axis=-1) * 255).astype(np.uint8))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--category-root", type=Path, required=True)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("../research_outputs/reports/patchcore_localization.png"))
    parser.add_argument("--image-size", type=int, default=256)
    args = parser.parse_args()

    root = args.category_root
    model = load_predictor("patchcore", args.checkpoint, args.image_size).to("cpu")
    ranked = []
    for image in sorted((root / "test/defect").glob("*.jpg")):
        score, heatmap = _predict(model, _load_image(image, args.image_size, "patchcore"))
        ranked.append((score, image, heatmap))
    if len(ranked) < 6:
        raise ValueError("Need at least six annotated defective test images")
    ranked.sort(key=lambda item: item[0])
    chosen = ranked[:3] + ranked[-3:]

    cell = chosen[0][2].shape[0]
    top = (args.image_size - cell) // 2
    header = 30
    canvas = Image.new("RGB", (cell * 3, (cell + header) * len(chosen)), "white")
    draw = ImageDraw.Draw(canvas)
    for row, (score, image_path, heatmap) in enumerate(chosen):
        y = row * (cell + header)
        draw.text((4, y + 6), f"{image_path.name}  image score={score:.3f}", fill="black")
        image = Image.open(image_path).convert("RGB").resize((args.image_size, args.image_size))
        image = image.crop((top, top, top + cell, top + cell))
        mask_path = root / "ground_truth/defect" / f"{image_path.stem}.png"
        mask = Image.open(mask_path).convert("L").resize(
            (args.image_size, args.image_size), Image.Resampling.NEAREST
        )
        mask = mask.crop((top, top, top + cell, top + cell))
        heat = heat_color(heatmap)
        overlay = Image.blend(image, heat, 0.45)
        canvas.paste(image, (0, y + header))
        canvas.paste(mask.convert("RGB"), (cell, y + header))
        canvas.paste(overlay, (2 * cell, y + header))
        for col, label in enumerate(("Input", "Ground truth mask", "PatchCore heatmap overlay")):
            draw.text((col * cell + 4, y + header - 18), label, fill="black")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(args.output)
    print(args.output)


if __name__ == "__main__":
    main()
