# Contributing

Thanks for helping improve DrainSight.

## Before opening a change

1. Keep the project description accurate: this is a YOLO11 **image-classification** model.
2. Do not add performance claims unless they are backed by a documented, held-out evaluation.
3. Do not commit datasets, prediction outputs, virtual environments, or temporary files.
4. Keep model checkpoints tracked with Git LFS.

## Local setup

```bash
python -m venv .venv
python -m pip install -e ".[dev]"
```

## Tests

```bash
python -m pytest
```

Add or update tests when changing prediction ranking, argument validation, or CLI behaviour.

## Model and dataset changes

Document dataset provenance, class definitions, class counts, split methodology, and evaluation metrics when they become available. Never evaluate generalization using only images that were used for training.

## Pull requests

Describe the change, how it was tested, and any limitations or follow-up work. Do not include personal or sensitive information in sample images.
