"""Stratified bootstrap interval for a saved benchmark's image AUROC."""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path


def auc(positive: list[float], negative: list[float]) -> float:
    """Mann–Whitney AUROC with half credit for ties."""
    return sum(1.0 if p > n else 0.5 if p == n else 0.0
               for p in positive for n in negative) / (len(positive) * len(negative))


def percentile(sorted_values: list[float], q: float) -> float:
    position = q * (len(sorted_values) - 1)
    lower = int(position)
    upper = min(lower + 1, len(sorted_values) - 1)
    weight = position - lower
    return sorted_values[lower] * (1 - weight) + sorted_values[upper] * weight


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("scores", type=Path, help="benchmark .scores.jsonl file")
    parser.add_argument("--replicates", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    rows = [json.loads(line) for line in args.scores.read_text().splitlines() if line.strip()]
    positive = [float(row["image_score"]) for row in rows if int(row["label"]) == 1]
    negative = [float(row["image_score"]) for row in rows if int(row["label"]) == 0]
    if not positive or not negative:
        parser.error("Both positive and negative scores are required")
    if args.replicates < 100:
        parser.error("Use at least 100 replicates")
    rng = random.Random(args.seed)
    draws = sorted(auc(rng.choices(positive, k=len(positive)),
                       rng.choices(negative, k=len(negative)))
                   for _ in range(args.replicates))
    result = {
        "source": str(args.scores), "n_defective": len(positive), "n_normal": len(negative),
        "image_auroc": auc(positive, negative),
        "bootstrap_95_percentile_ci": [percentile(draws, .025), percentile(draws, .975)],
        "replicates": args.replicates, "seed": args.seed,
        "interpretation": "Within-fold image resampling; excludes training, threshold and site-shift uncertainty.",
    }
    path = args.scores.with_suffix(".bootstrap.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(path)


if __name__ == "__main__":
    main()
