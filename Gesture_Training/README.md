# Team gesture classifier

From the repository root, run the following with Python 3.10 or newer in your
Python environment:

```sh
python -m pip install -r Gesture_Training/requirements.txt
python Gesture_Training/train_model.py
python Gesture_Training/evaluate_model.py
```

Training fits a Random Forest with `random_state=42` on the 686 rows in
`data/gestures_train.csv` and writes `Gesture_Training/gesture_model.joblib`.
Pass 63 landmark coordinates in order from `lm_00_x, lm_00_y, lm_00_z`
through `lm_20_x, lm_20_y, lm_20_z`. Use the collector's mirrored camera
convention and MediaPipe image-space coordinates. The model learns the
`gesture` label. The evaluation script uses participant and session IDs to
group the results.

The saved model scored **144/171 (84.21%)** on `data/gestures_test.csv`.
**Balanced accuracy was 83.60%** (mean recall across gestures), and
**macro F1 was 84.07%** (mean F1 across gestures). A baseline that always
predicts `point_right`, one of the two most frequent training gestures,
scored **27/171 (15.79%)**. The baseline breaks training-count ties in
alphabetical order.

| Gesture | Correct / tested |
| --- | ---: |
| Fist | 12 / 20 |
| Open palm | 12 / 16 |
| Pinch | 23 / 24 |
| Point down | 18 / 19 |
| Point left | 17 / 21 |
| Point right | 24 / 27 |
| Point up | 15 / 17 |
| Two fingers | 23 / 27 |

The most frequent mix-ups were fist predicted as pinch (5) and point left
predicted as point right (3). The evaluator prints the full confusion matrix,
with actual gestures as rows and predicted gestures as columns. It reports
counts and accuracy percentages for each gesture and participant/session.
Each mix-up percentage uses the total test count for the actual gesture.
The per-gesture table shows training and test counts, recall (the share of
actual examples correctly labeled), precision (the share of predictions
of that gesture that were correct), and F1 (the harmonic mean of precision
and recall).

Both splits contain samples from the same four contributors and recording
sessions. The score applies to held-out samples from those sessions.
Evaluation on a new volunteer is a separate live test.

## Preserved earlier work

Suliman's webcam tracking and gesture-training prototype is preserved here as the
starting point for the team's next stage. It has not been discarded.

`old-gesture-demo/` contains his original:

- `hand_tracking.py`: webcam, hand-point drawing, sample capture, and live predictions.
- `train_model.py`: Random Forest training script.
- `gestures.csv`: all 445 original labeled coordinate samples, unchanged.
- `gesture_model.joblib`: the original saved classifier, unchanged.

The archived webcam demo references the path to `hand_landmarker.task`,
which remains at the repository root and is shared with the new collector.

The new collector reuses the MediaPipe tracking approach and hand-skeleton
connections. It does not load the old gesture classifier or mix the original
samples into newly collected data. This allows the team to document the source,
person, session, and label of every new example.

To revisit the earlier demo in an environment with the collector dependencies,
plus `joblib==1.6.0` and `scikit-learn==1.9.1`, run from the repo root:

```powershell
python Gesture_Training/old-gesture-demo/hand_tracking.py
```

The original classifier artifact identifies scikit-learn 1.9.1 as its training
version. Archived training writes only to this archived folder. The current
collector is launched using **Collect Gestures.cmd** at the repository root.
