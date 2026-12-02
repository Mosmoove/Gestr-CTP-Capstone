import csv
import time
from pathlib import Path

import cv2
import mediapipe as mp
from joblib import load
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

project_folder = Path(__file__).parent
# The shared MediaPipe asset is still used by the new collector at the repo root.
model_path = project_folder.parents[1] / "hand_landmarker.task"
model = load(project_folder.parent / "gesture_model.joblib")
#load the model from the parent folder
csv_path = project_folder / "gestures.csv"

options = vision.HandLandmarkerOptions(
    base_options=python.BaseOptions(model_asset_path=str(model_path)),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1
)

# Lines connecting the wrist and fingers
connections = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (0, 17), (17, 18), (18, 19), (19, 20)
]

labels = {
    ord("1"): "open_palm",   # Neutral: no action
    ord("2"): "fist",        # Left Click
    ord("3"): "point_up",    # W
    ord("4"): "point_down",  # S
    ord("5"): "point_left",  # A
    ord("6"): "point_right", # D
    ord("7"): "two_fingers", # Space
    ord("8"): "pinch"        # Right Click
}

with vision.HandLandmarker.create_from_options(options) as detector:
    camera = cv2.VideoCapture(0)

    try:
        if not camera.isOpened():
            raise RuntimeError("Could not open the camera.")

        start_time = time.monotonic()
        last_timestamp = -1

        while True:
            success, frame = camera.read()
            if not success:
                print("Could not read the camera.")
                break

            frame = cv2.flip(frame, 1)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

            elapsed_ms = int((time.monotonic() - start_time) * 1000)
            timestamp = max(elapsed_ms, last_timestamp + 1)
            last_timestamp = timestamp

            result = detector.detect_for_video(image, timestamp)
            height, width = frame.shape[:2]

            prediction = "No hand detected"
            coordinates = []

            if result.hand_landmarks:
                hand = result.hand_landmarks[0]

                points = [
                    (int(point.x * width), int(point.y * height))
                    for point in hand
                ]

                for first, second in connections:
                    cv2.line(frame, points[first], points[second], (0, 255, 0), 2)

                for point in points:
                    cv2.circle(frame, point, 5, (0, 0, 255), -1)

                for point in hand:
                    coordinates.extend([point.x, point.y, point.z])

                prediction = model.predict([coordinates])[0]

            cv2.putText(
                frame, prediction, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2
            )

            cv2.imshow("Gestr - 1: Save open palm | 2: Save fist | Q: Quit", frame)
            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                break

            if key in labels:
                if not coordinates:
                    print("No hand detected. Try again.")
                    continue

                label = labels[key]

                with csv_path.open("a", newline="") as file:
                    csv.writer(file).writerow([label] + coordinates)

                print(f"Saved: {label}")

    finally:
        camera.release()
        cv2.destroyAllWindows()
