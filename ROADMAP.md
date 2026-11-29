# GESTR Roadmap

Gestr uses MediaPipe to find hand landmarks, a classifier to recognize eight poses, and gesture mappings to control a game. The capstone measures which poses the classifier recognizes reliably and what happens when those predictions become game inputs.

Pick a workstream, add your name beside it, and check off each deliverable when it is done.

## Complete

- [x] Build the Electron UI prototype with Home, Mappings, Gesture Settings, and Camera tabs.
- [x] Choose the initial gestures, controls, and game for the demo.
- [x] Build the webcam collector. MediaPipe finds 21 landmarks, the preview draws the skeleton, and each save records the 63 coordinates with the gesture selected in the dropdown.
- [x] Collect the first team dataset. The four committed CSVs contain 857 samples from four people, one session each. Every person recorded all eight gestures, including open palm for neutral.
- [x] Merge the team dataset into [gestures_master.csv](data/gestures_master.csv) and prepare fixed [training](data/gestures_train.csv) and [test](data/gestures_test.csv) files. The test set contains about 20% of each person's samples for each gesture. The split contains 686 training rows and 171 test rows.
- [x] Preserve [Suliman's earlier webcam and Random Forest demo](Gesture_Training/README.md) as a starting point for live prediction and training.

## 1. Train and evaluate the classifier

- [x] Load the fixed CSV splits and train the Random Forest on the 63 landmark columns using `gesture` as the label.
- [x] Evaluate the classifier on the test CSV. Report the overall score, correct counts per gesture and participant/session, and a confusion matrix.
- [x] Save the model and document the [training data, input order, results, and reproduction commands](Gesture_Training/README.md).

## 2. Run the new model on the webcam

- [ ] Reuse the collector's MediaPipe tracking and the earlier demo's live prediction flow. Feed the classifier the same 63 values in the same order with the same mirrored-camera convention used in collection. Show the predicted gesture and a clear no-hand state in a Python webcam preview.
- [ ] Have a volunteer try each of the eight poses several times. Record correct, missed, or incorrect predictions by gesture. Test holding a pose, switching poses, and taking the hand out of frame.
- [ ] Hand off the live prediction to the desktop workstream with a consistent gesture label and a no-hand state.

## 3. Connect the Windows app and finish the demo

- [ ] Show the real camera preview and predicted gesture in Electron. Connect the existing mappings to the agreed demo actions. The collector uses open palm as neutral, so update the prototype's Open Palm → E mapping to match.
- [ ] Wire start, pause, and stop. Release held controls on neutral, hand loss, pause, or stop.
- [ ] Run a short round in the chosen game. Write down the intended action, what happened, and whether any input was missed, triggered accidentally, or felt delayed. Check that the controls release when the hand disappears.
- [ ] Package the Windows build and prepare the demo and presentation. Show the dataset counts, the held-out test results, and one gameplay finding that explains what worked or what needs improvement.
