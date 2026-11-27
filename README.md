# DrainSight

**Experimental storm-drain condition classification with a custom-trained YOLO11 image-classification model.**

DrainSight predicts which of three visible conditions best matches an input image:

| Class | Meaning |
|---|---|
| `Open` | The drain appears unobstructed. |
| `Leaf-clogged` | Leaves appear to obstruct the drain. |
| `Underwater` | Water covers or submerges the visible drain. |

> **Research prototype:** the model was trained on 188 images. Its accuracy and real-world generalization have not yet been independently measured. Do not use its predictions as the sole basis for maintenance, safety, or flood-response decisions.

## Repository layout

```text
DrainSight/
├── .github/workflows/tests.yml
├── src/
│   ├── __init__.py
│   └── predict.py
├── tests/
│   └── test_predict.py
├── weights/
│   └── drainsight-yolo11-cls.pt   # tracked with Git LFS
├── .gitattributes
├── .gitignore
├── LICENSE
├── MODEL.md
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- Git and Git LFS
- The trained checkpoint (included through Git LFS)

## Get started

Clone the repository and fetch the model weights:

```bash
git lfs install
git clone https://github.com/okyanus-11/DrainSight.git
cd DrainSight
git lfs pull
```

Create a virtual environment:

**Windows PowerShell**
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**Linux / macOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run predictions

Classify one image:

```bash
python src/predict.py path/to/drain.jpg
```

Show the top three class scores (the default):

```bash
python src/predict.py path/to/drain.jpg --top 3
```

Use a custom checkpoint, CPU inference, and avoid saving output:

```bash
python src/predict.py path/to/drain.jpg --model weights/drainsight-yolo11-cls.pt --device cpu --no-save
```

The source can also be a video path, URL, or webcam index:

```bash
python src/predict.py 0
```

By default, Ultralytics saves prediction output under `runs/`. Use `--no-save` to disable this. Run `python src/predict.py --help` for all options.

## Model details

| Property | Value |
|---|---|
| Model family | Ultralytics YOLO11 |
| Task | Image classification |
| Classes | 3 |
| Training images | 188 |
| Checkpoint | `weights/drainsight-yolo11-cls.pt` |
| Weight distribution | Git LFS |

See [MODEL.md](MODEL.md) for checkpoint details and reproducibility notes.

## Training infrastructure

DrainSight's model was trained using **[EVREN](https://evren.ssyz.org.tr/)**, an end-to-end MLOps and AI development platform developed by Türkiye's **Presidency of Defence Industries (SSB)**. EVREN provides infrastructure for dataset preparation, model training, testing, and deployment.

This is an acknowledgment of the platform used for model training. DrainSight is an independent project and is not an official SSB project; this mention does not imply endorsement, sponsorship, or affiliation.

## Evaluation status

The dataset size is currently known, but the following have not yet been documented:

- Per-class image counts and class balance
- Train/validation/test split and split methodology
- Precision, recall, F1-score, and confusion matrix
- Performance on images captured outside the training environment

These should be measured on a held-out test set before making reliability claims. Avoid evaluating on training images and presenting those results as generalization performance.

## Limitations

Predictions can be affected by lighting, camera angle, reflections, debris, drain design, image quality, and local weather conditions. A single image may not show the full drain or the wider drainage system. The model classifies an image; it does not measure water depth, flow rate, blockage severity, or flood risk.

## Development

Run the lightweight unit tests:

```bash
python -m pip install pytest
python -m pytest
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines.

## License

DrainSight is licensed under the **MIT License**. You may use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the software, subject to the conditions in the [LICENSE](LICENSE) file.

The MIT License requires including the copyright and permission notice in copies or substantial portions of the software. The software is provided "AS IS", without warranty of any kind.
