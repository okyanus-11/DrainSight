# Model weights

DrainSight uses a custom-trained **YOLO11 image-classification** checkpoint.

| Field | Value |
|---|---|
| Filename | `drainsight-yolo11-cls.pt` |
| Repository path | `weights/drainsight-yolo11-cls.pt` |
| Task | Image classification |
| Classes | Open, Leaf-clogged, Underwater |
| Training images | 188 |
| Distribution | Git LFS |

## Downloading

A normal clone should fetch LFS objects when Git LFS is installed. If the checkpoint is missing or the file contains a short LFS pointer instead of binary weights, run:

```bash
git lfs install
git lfs pull
```

## Adding or updating weights

```bash
git lfs install
git lfs track "*.pt"
git add .gitattributes weights/drainsight-yolo11-cls.pt
git commit -m "Update DrainSight model weights"
git push
```

Verify that Git LFS tracks the checkpoint:

```bash
git check-attr filter -- weights/drainsight-yolo11-cls.pt
```

The expected result includes `filter: lfs`.

## Important evaluation notes

The reported training set contains 188 images. Dataset balance, split details, and independent evaluation metrics have not yet been supplied. Do not infer accuracy from training loss or predictions on training images. Keep a separate held-out test set and report per-class precision, recall, F1-score, and a confusion matrix before making performance claims.

The checkpoint is a research prototype, not a validated drainage inspection or flood-warning system.
