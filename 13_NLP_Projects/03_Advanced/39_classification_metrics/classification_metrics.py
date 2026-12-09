"""Advanced 39 - Classification Metrics Toolkit

Compute a confusion matrix, precision, recall and F1.

Run:
    python classification_metrics.py
"""
TRUE = ["pos", "pos", "pos", "neg", "neg", "neg", "neutral", "neutral", "neutral", "pos", "neg", "neutral"]
PREDICTED = ["pos", "pos", "neg", "neg", "neg", "pos", "neutral", "pos", "neutral", "neg", "neg", "neutral"]
LABELS = ["pos", "neg", "neutral"]


def confusion(true, predicted, labels):
    matrix = {actual: {guess: 0 for guess in labels} for actual in labels}
    for actual, guess in zip(true, predicted):
        matrix[actual][guess] += 1
    return matrix


def metrics(matrix, labels):
    results = {}
    for label in labels:
        true_positive = matrix[label][label]
        false_positive = sum(matrix[other][label] for other in labels if other != label)
        false_negative = sum(matrix[label][other] for other in labels if other != label)
        precision = true_positive / (true_positive + false_positive) if true_positive + false_positive else 0.0
        recall = true_positive / (true_positive + false_negative) if true_positive + false_negative else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        results[label] = {"precision": precision, "recall": recall, "f1": f1,
                          "support": true_positive + false_negative}
    return results


def main():
    matrix = confusion(TRUE, PREDICTED, LABELS)
    print("Confusion matrix (rows=true, cols=predicted):")
    print("        " + " ".join(f"{label:>7}" for label in LABELS))
    for actual in LABELS:
        print(f"{actual:<7} " + " ".join(f"{matrix[actual][guess]:7d}" for guess in LABELS))
    results = metrics(matrix, LABELS)
    print("\nPer class:")
    for label in LABELS:
        row = results[label]
        print(f"  {label:<7} precision={row['precision']:.3f} recall={row['recall']:.3f} "
              f"f1={row['f1']:.3f} support={row['support']}")
    macro = {key: sum(results[label][key] for label in LABELS) / len(LABELS)
             for key in ("precision", "recall", "f1")}
    print("Macro:", {key: round(value, 3) for key, value in macro.items()})
    accuracy = sum(a == b for a, b in zip(TRUE, PREDICTED)) / len(TRUE)
    print("Accuracy:", round(accuracy, 3))
    return results


if __name__ == "__main__":
    main()
