"""Advanced 40 - ROC Curve and AUC

Evaluate a scorer across every threshold with ROC and AUC.

Run:
    python roc_auc.py
"""
SCORES = [0.95, 0.90, 0.82, 0.75, 0.68, 0.60, 0.52, 0.45, 0.30, 0.22]
LABELS = [1, 1, 1, 1, 0, 1, 0, 1, 0, 0]


def roc(labels, scores):
    pairs = sorted(zip(scores, labels), reverse=True)
    positives = sum(labels)
    negatives = len(labels) - positives
    points = [(0.0, 0.0)]
    true_positive = false_positive = 0
    for score, label in pairs:
        if label == 1:
            true_positive += 1
        else:
            false_positive += 1
        points.append((false_positive / negatives, true_positive / positives))
    return points


def auc(points):
    area = 0.0
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        area += (x2 - x1) * (y1 + y2) / 2
    return area


def main():
    points = roc(LABELS, SCORES)
    print("Threshold walk (FPR, TPR):")
    for fpr, tpr in points:
        print(f"  FPR={fpr:.2f} TPR={tpr:.2f}")
    score = auc(points)
    print("AUC:", round(score, 3))
    correct = sum((score_value >= 0.5) == label for score_value, label in zip(SCORES, LABELS))
    print("Accuracy at 0.5:", round(correct / len(LABELS), 3))
    best = max(zip(points, range(len(points))), key=lambda item: item[0][1] - item[0][0])
    print("Best threshold point:", best[0])
    return score


if __name__ == "__main__":
    main()
