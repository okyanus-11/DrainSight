from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL = ROOT / "weights" / "drainsight-yolo11-cls.pt"


def positive_int(value: str) -> int:
    """argparse type that rejects zero and negative values."""
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc
    if parsed < 1:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return parsed


def confidence_value(value: str) -> float:
    """Parse a confidence value in the inclusive [0, 1] range."""
    try:
        parsed = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a number") from exc
    if not 0.0 <= parsed <= 1.0:
        raise argparse.ArgumentTypeError("must be between 0 and 1")
    return parsed


def top_class_predictions(
    probabilities: Sequence[float], names: dict[int, str], top_k: int
) -> list[tuple[str, float]]:
    """Return the highest-scoring class names and probabilities."""
    ranked = sorted(enumerate(probabilities), key=lambda item: item[1], reverse=True)
    return [
        (names.get(class_id, str(class_id)), float(score))
        for class_id, score in ranked[:top_k]
    ]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Classify storm-drain images with the DrainSight YOLO11 model."
    )
    parser.add_argument(
        "source",
        help="Image/video path, URL, or webcam index (for example: 0).",
    )
    parser.add_argument(
        "--model",
        type=Path,
        default=DEFAULT_MODEL,
        help=f"Model weights (default: {DEFAULT_MODEL}).",
    )
    parser.add_argument(
        "--top",
        type=positive_int,
        default=3,
        help="Number of highest-scoring classes to display (default: 3).",
    )
    parser.add_argument(
        "--conf",
        type=confidence_value,
        default=0.25,
        help="Confidence threshold in the range 0–1 (default: 0.25).",
    )
    parser.add_argument(
        "--device",
        help="Inference device accepted by Ultralytics, such as 'cpu' or '0'.",
    )
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Do not save prediction output to the runs/ directory.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.model.is_file():
        parser.error(
            f"model not found: {args.model}. "
            "Place drainsight-yolo11-cls.pt in the repository's weights/ directory "
            "or pass --model PATH."
        )

    # Import lazily so CLI helpers and unit tests do not require PyTorch at import time.
    try:
        from ultralytics import YOLO
    except ImportError as exc:
        raise SystemExit(
            "Ultralytics is not installed. Run: python -m pip install -r requirements.txt"
        ) from exc

    source: str | int = int(args.source) if args.source.isdecimal() else args.source
    model = YOLO(str(args.model))

    predict_options = {
        "source": source,
        "conf": args.conf,
        "save": not args.no_save,
        "verbose": False,
    }
    if args.device is not None:
        predict_options["device"] = args.device

    results = model.predict(**predict_options)
    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}: {result.path}")

        if result.probs is not None:
            probabilities = result.probs.data.detach().cpu().tolist()
            for class_name, score in top_class_predictions(
                probabilities, result.names, args.top
            ):
                print(f"  {class_name}: {score:.2%}")
        elif result.boxes is not None:
            for box in result.boxes:
                class_id = int(box.cls.item())
                score = float(box.conf.item())
                print(f"  {result.names[class_id]}: {score:.2%}")
        else:
            print("  The model returned no class probabilities or detection boxes.")

    if not args.no_save:
        print("\nPrediction output is saved by Ultralytics under runs/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
