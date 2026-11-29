"""Report accuracy and confusions on the team's fixed test split."""

from collections import Counter

from joblib import load
from sklearn.metrics import confusion_matrix

from train_model import DATA_DIR, MODEL_PATH, load_samples


def main():
    features, actual, sessions = load_samples(DATA_DIR / "gestures_test.csv")
    model = load(MODEL_PATH)
    predicted = model.predict(features)
    labels = sorted(set(actual).union(model.classes_))
    matrix = confusion_matrix(actual, predicted, labels=labels)

    correct = int(matrix.trace())
    print(f"Overall accuracy: {correct}/{len(actual)} ({correct / len(actual):.2%})")

    print("\nCorrect per gesture")
    for index, label in enumerate(labels):
        total = int(matrix[index].sum())
        print(f"{label}: {matrix[index, index]}/{total}")

    print("\nConfusion matrix (rows = actual, columns = predicted)")
    width = max(len(label) for label in labels) + 2
    print(" " * width + "".join(f"{label:>{width}}" for label in labels))
    for label, row in zip(labels, matrix):
        print(f"{label:<{width}}" + "".join(f"{count:>{width}}" for count in row))

    print("\nGesture mix-ups (actual -> predicted)")
    mixups = Counter(
        (expected, prediction)
        for expected, prediction in zip(actual, predicted)
        if expected != prediction
    )
    for (expected, prediction), count in mixups.most_common():
        print(f"{expected} -> {prediction}: {count}")
    if not mixups:
        print("None")

    print("\nCorrect per participant and session")
    session_totals = Counter(sessions)
    session_correct = Counter(
        session
        for session, expected, prediction in zip(sessions, actual, predicted)
        if expected == prediction
    )
    for (participant, session), total in sorted(session_totals.items()):
        print(f"{participant} / {session}: {session_correct[participant, session]}/{total}")


if __name__ == "__main__":
    main()
