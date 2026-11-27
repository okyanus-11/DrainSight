# Model weights

The trained checkpoint is named:

`drainsight-yolo11-cls.pt`

Expected location:

`weights/drainsight-yolo11-cls.pt`

The checkpoint is approximately 54.4 MiB. Store and distribute it with Git LFS:

```bash
git lfs install
git lfs track "*.pt"
git add .gitattributes weights/drainsight-yolo11-cls.pt
git commit -m "Add DrainSight YOLO11 classification weights"
git push
```

Do not rename the checkpoint's internal architecture or claim a different task. The provided inference traceback indicates Ultralytics is loading it through its classification predictor.
