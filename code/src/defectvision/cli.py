from __future__ import annotations

import argparse
from pathlib import Path

from .data import validate_dataset


def main() -> None:
    parser = argparse.ArgumentParser(prog="defectvision")
    sub = parser.add_subparsers(dest="command", required=True)
    val = sub.add_parser("validate-data"); val.add_argument("--data-root", type=Path, required=True)
    val.add_argument("--skip-hashes", action="store_true", help="validate metadata and references without reading image bytes")
    train = sub.add_parser("train")
    train.add_argument("--model", choices=["patchcore", "efficientad"], required=True)
    train.add_argument("--category", required=True); train.add_argument("--data-root", type=Path, required=True)
    train.add_argument("--output", type=Path, required=True); train.add_argument("--image-size", type=int, default=256)
    train.add_argument("--resume-checkpoint", type=Path)
    bench = sub.add_parser("benchmark")
    bench.add_argument("--model", choices=["patchcore", "efficientad"], required=True)
    bench.add_argument("--category", required=True); bench.add_argument("--data-root", type=Path, required=True)
    bench.add_argument("--checkpoint", type=Path, required=True); bench.add_argument("--output", type=Path, required=True)
    bench.add_argument("--image-size", type=int, default=256); bench.add_argument("--threshold", type=float)
    bench.add_argument("--device", choices=["auto", "cpu", "mps", "cuda"], default="auto")
    args = parser.parse_args()
    if args.command == "validate-data":
        errors = validate_dataset(args.data_root, check_hashes=not args.skip_hashes)
        if errors:
            for error in errors: print(f"ERROR: {error}")
            raise SystemExit(1)
        print("Dataset structure and metadata validated." + (" Image hashes were skipped." if args.skip_hashes else " Image hashes validated."))
    elif args.command == "train":
        from .engine import train
        print(train(args.model, args.category, args.data_root, args.output, args.image_size,
                    resume_checkpoint=args.resume_checkpoint))
    elif args.command == "benchmark":
        from .engine import benchmark
        print(benchmark(args.model, args.category, args.data_root, args.checkpoint,
                        args.output, args.image_size, args.threshold, args.device))


if __name__ == "__main__":
    main()
