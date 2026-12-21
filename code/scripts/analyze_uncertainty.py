"""Summarize uncertainty of fixed-threshold error rates from saved benchmarks."""

from __future__ import annotations

import json
import math
from pathlib import Path


REPORTS = Path(__file__).resolve().parents[2] / "research_outputs" / "reports"
SOURCES = {
    ("PatchCore", 0): "patchcore_ksdd_fold0_20261216_192623.json",
    ("PatchCore", 1): "patchcore_ksdd_fold1_20261219_010958.json",
    ("PatchCore", 2): "patchcore_ksdd_fold2_20261219_011502.json",
    ("EfficientAD", 0): "efficientad_ksdd_fold0_20261216_191412.json",
    ("EfficientAD", 1): "efficientad_ksdd_fold1_20261219_132740.json",
    ("EfficientAD", 2): "efficientad_ksdd_fold2_20261219_162617.json",
}


def wilson_interval(successes: int, total: int, z: float = 1.959963984540054) -> tuple[float, float]:
    if total <= 0:
        raise ValueError("total must be positive")
    p = successes / total
    denominator = 1 + z * z / total
    center = (p + z * z / (2 * total)) / denominator
    radius = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / denominator
    return max(0.0, center - radius), min(1.0, center + radius)


def format_rate(count: int, total: int) -> str:
    low, high = wilson_interval(count, total)
    return f"{count}/{total} ({100 * count / total:.1f}%; 95% Wilson CI {100 * low:.1f}–{100 * high:.1f}%)"


def main() -> None:
    lines = [
        "# Uncertainty at the reported operating threshold",
        "",
        "Computed from the six tracked JSON benchmarks, without retraining or changing thresholds. "
        "Intervals are Wilson score intervals for binomial proportions. They describe sampling "
        "uncertainty conditional on these held-out images; they do not account for batch/site shift "
        "or training randomness.",
        "",
        "| Model | Fold | Missed defects | False rejects | Image AUROC |",
        "|---|---:|---|---|---:|",
    ]
    for (model, fold), filename in SOURCES.items():
        d = json.loads((REPORTS / filename).read_text())
        positives = int(d["n_defective"])
        normals = int(d["n_normal"])
        missed = round(float(d["missed_defect_rate"]) * positives)
        rejected = round(float(d["false_rejection_rate"]) * normals)
        if not math.isclose(missed / positives, d["missed_defect_rate"], abs_tol=1e-8):
            raise ValueError(f"Nonintegral missed-defect count in {filename}")
        if not math.isclose(rejected / normals, d["false_rejection_rate"], abs_tol=1e-8):
            raise ValueError(f"Nonintegral false-reject count in {filename}")
        lines.append(
            f"| {model} | {fold} | {format_rate(missed, positives)} | "
            f"{format_rate(rejected, normals)} | {d['image_auroc']:.3f} |"
        )
    lines += [
        "",
        "AUROC confidence intervals cannot be reconstructed from these aggregate JSON values; "
        "per-image predictions or a fresh evaluation are required. The same physical products "
        "can appear in different official folds, so fold counts must not be pooled as independent "
        "observations. The p99 threshold uses only 42 normal validation images per fold, which "
        "adds calibration uncertainty not shown in these intervals.",
        "",
        "Regenerate with `python scripts/analyze_uncertainty.py` from `code/`.",
        "",
    ]
    output = REPORTS / "OPERATING_POINT_UNCERTAINTY.md"
    output.write_text("\n".join(lines))
    print(output)


if __name__ == "__main__":
    main()
