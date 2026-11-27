# DrainSight

An experimental computer-vision project for classifying floor storm-drain conditions with a custom-trained YOLO11 image-classification model.

## What it classifies

- **Open** — the drain appears open.
- **Leaf-clogged** — leaves obstruct the drain.
- **Underwater** — the drain is covered or submerged by water.

## Model

| Property | Value |
|---|---|
| Architecture family | Ultralytics YOLO11 |
| Task | Image classification |
| Weights | `weights/drainsight-yolo11-cls.pt` |
| Training images | 188 |
| Classes | 3 |

The model was trained on 188 images. This is an early experimental dataset; performance and generalization have not yet been independently established. Do not treat predictions as a substitute for on-site inspection or flood-risk assessment.

## Setup

Python 3.10+ is recommended.

```bash
python -m venv .venv
```

Activate the environment, then install dependencies:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Linux / macOS**
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

## Run an image

Place the model at `weights/drainsight-yolo11-cls.pt`, then run:

```bash
python src/predict.py path/to/image.jpg
```

Optional confidence display:

```bash
python src/predict.py path/to/image.jpg --top 3
```

The script prints the most likely class and its confidence. Ultralytics also writes prediction output under its normal `runs/classify/predict` directory when saving is enabled.

## Model file distribution

The trained weights are approximately 54.4 MiB. They should be committed with **Git LFS**, not as a regular Git blob. See [Git LFS](https://git-lfs.com/) and the repository's model instructions once the weights are uploaded.

## Dataset and evaluation

- Training dataset size: 188 images (reported by the project owner).
- Per-class image counts, validation/test split, precision, recall, F1-score, and confusion matrix: not yet provided.
- No claim of production readiness is made.

## Limitations

This is an experimental classifier. Lighting, camera angle, water reflections, debris, drain design, and environmental conditions may affect predictions. A prediction only describes the image presented to the model; it does not establish the actual condition of an entire drainage system.

## License

No project license has been specified yet. Until one is added, reuse and redistribution are not granted by this repository.
