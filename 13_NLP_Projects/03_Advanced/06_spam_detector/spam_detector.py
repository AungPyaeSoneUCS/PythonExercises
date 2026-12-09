"""Advanced 06 - Spam Detector

Build a Naive Bayes spam filter and evaluate precision and recall.

Run:
    python spam_detector.py
"""
import math
import re
from collections import Counter, defaultdict

TRAIN = [
    ("win a free prize now", "spam"), ("claim your cash reward today", "spam"),
    ("limited offer buy now", "spam"), ("congratulations you won a free gift", "spam"),
    ("cheap loans click here", "spam"), ("urgent prize claim", "spam"),
    ("meeting at noon tomorrow", "ham"), ("project report attached", "ham"),
    ("lunch with the team", "ham"), ("please review the document", "ham"),
    ("your invoice is ready", "ham"), ("see you at the office", "ham"),
]
TEST = [("free prize click now", "spam"), ("project meeting tomorrow", "ham"),
        ("claim your free gift", "spam"), ("invoice attached for review", "ham"),
        ("urgent cash offer", "spam"), ("lunch at noon", "ham")]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def train(data, smoothing=1.0):
    counts = defaultdict(Counter)
    priors = Counter()
    vocabulary = set()
    for text, label in data:
        tokens = tokenize(text)
        counts[label].update(tokens)
        priors[label] += 1
        vocabulary.update(tokens)
    total = len(data)
    log_priors = {label: math.log(count / total) for label, count in priors.items()}
    log_likelihoods = {}
    for label in counts:
        total_words = sum(counts[label].values())
        log_likelihoods[label] = {
            word: math.log((counts[label][word] + smoothing) / (total_words + smoothing * len(vocabulary)))
            for word in vocabulary
        }
    return log_priors, log_likelihoods, vocabulary


def predict(text, log_priors, log_likelihoods):
    scores = {}
    tokens = tokenize(text)
    for label in log_priors:
        score = log_priors[label]
        for token in tokens:
            score += log_likelihoods[label].get(token, math.log(1e-6))
        scores[label] = score
    return max(scores, key=scores.get), scores


def main():
    log_priors, log_likelihoods, vocabulary = train(TRAIN)
    print("Vocabulary size:", len(vocabulary))
    tp = fp = fn = tn = 0
    for text, expected in TEST:
        predicted, _ = predict(text, log_priors, log_likelihoods)
        if predicted == "spam" and expected == "spam":
            tp += 1
        elif predicted == "spam" and expected == "ham":
            fp += 1
        elif predicted == "ham" and expected == "spam":
            fn += 1
        else:
            tn += 1
        print(f"{text:<30} predicted={predicted:<4} expected={expected}")
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    print("Confusion: TP=%d FP=%d FN=%d TN=%d" % (tp, fp, fn, tn))
    print(f"Precision={precision:.3f} Recall={recall:.3f} F1={f1:.3f}")
    return precision, recall, f1


if __name__ == "__main__":
    main()
