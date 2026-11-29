"""Report accuracy and confusions on the team's fixed test split."""

from collections import Counter

from joblib import load
from sklearn.metrics import confusion_matrix, precision_recall_fscore_support

from train_model import DATA_DIR, MODEL_PATH, load_samples


def format_rate(count, total):
    if total == 0:
        return f"{count}/{total} (N/A)"
    return f"{count}/{total} ({count / total:.2%})"


def main():
    _, training_labels, training_sessions = load_samples(DATA_DIR / "gestures_train.csv")
    features, actual, sessions = load_samples(DATA_DIR / "gestures_test.csv")
    model = load(MODEL_PATH)
    predicted = model.predict(features)
    labels = sorted(set(actual).union(predicted, model.classes_))
    matrix = confusion_matrix(actual, predicted, labels=labels)
    training_totals = Counter(training_labels)
    gesture_totals = Counter(actual)
    majority_label = max(sorted(training_totals), key=training_totals.get)
    precision, recall, f1, support = precision_recall_fscore_support(
        actual, predicted, labels=labels, zero_division=0
    )

    print("Dataset")
    print(f"Training: {len(training_labels)} samples across {len(set(training_sessions))} sessions")
    print(f"Test: {len(actual)} samples across {len(set(sessions))} sessions")
    print(f"Sessions present in both splits: {len(set(training_sessions) & set(sessions))}")

    print("\nModel performance")
    correct = int(matrix.trace())
    print(f"Overall accuracy: {format_rate(correct, len(actual))}")
    print(
        f"Most frequent training gesture baseline ({majority_label}): "
        f"{format_rate(gesture_totals[majority_label], len(actual))}"
    )
    represented = support > 0
    print(f"Balanced accuracy (mean recall): {recall[represented].mean():.2%}")
    print(f"Macro F1 (equal weight per tested gesture): {f1[represented].mean():.2%}")

    print("\nPer-gesture performance")
    print(f"{'Gesture':<14} {'Train':>5} {'Correct/test (recall)':>23} {'Precision':>10} {'F1':>8}")
    for index, label in enumerate(labels):
        correct_rate = format_rate(matrix[index, index], gesture_totals[label])
        print(
            f"{label:<14} {training_totals[label]:>5} {correct_rate:>23} "
            f"{precision[index]:>10.2%} {f1[index]:>8.2%}"
        )

    print("\nConfusion matrix (rows = actual, columns = predicted)")
    width = max(len(label) for label in labels) + 2
    print(" " * width + "".join(f"{label:>{width}}" for label in labels))
    for label, row in zip(labels, matrix):
        print(f"{label:<{width}}" + "".join(f"{count:>{width}}" for count in row))

    print("\nGesture mix-ups (actual -> predicted, share of actual gesture)")
    mixups = Counter(
        (expected, prediction)
        for expected, prediction in zip(actual, predicted)
        if expected != prediction
    )
    for (expected, prediction), count in mixups.most_common():
        print(f"{expected} -> {prediction}: {format_rate(count, gesture_totals[expected])}")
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
        correct = session_correct[participant, session]
        print(f"{participant} / {session}: {format_rate(correct, total)}")


if __name__ == "__main__":
    main()
