from __future__ import annotations

import argparse
from pathlib import Path

from ultralytics import YOLO


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL = ROOT / "weights" / "drainsight-yolo11-cls.pt"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Classify a storm-drain image with the DrainSight YOLO11 model."
    )
    parser.add_argument("source", help="Path to an image or video, or a webcam index such as 0.")
    parser.add_argument("--model", type=Path, default=DEFAULT_MODEL, help="Path to model weights.")
    parser.add_argument("--top", type=int, default=3, help="Number of top classes to print.")
    parser.add_argument("--conf", type=float, default=0.25, help="Prediction confidence threshold.")
    args = parser.parse_args()

    if not args.model.is_file():
        raise SystemExit(
            f"Model not found: {args.model}\n"
            "Download the DrainSight weights and place them in the weights/ directory."
        )

    source: str | int = int(args.source) if args.source.isdigit() else args.source
    model = YOLO(str(args.model))
    results = model.predict(source=source, conf=args.conf, save=True, verbose=False)

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}: {result.path}")

        if result.probs is not None:
            names = result.names
            top = result.probs.top5[: max(1, args.top)]
            for class_id in top:
                confidence = float(result.probs.data[class_id])
                print(f"  {names[class_id]}: {confidence:.2%}")
        elif result.boxes is not None:
            for box in result.boxes:
                class_id = int(box.cls.item())
                confidence = float(box.conf.item())
                print(f"  {result.names[class_id]}: {confidence:.2%}")
        else:
            print("  The model returned no class probabilities or detection boxes.")

    print("\nPrediction output saved by Ultralytics under runs/.")


if __name__ == "__main__":
    main()
