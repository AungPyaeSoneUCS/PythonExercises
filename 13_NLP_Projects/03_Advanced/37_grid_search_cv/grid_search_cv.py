"""Advanced 37 - Grid Search with Cross-Validation

Search smoothing values with k-fold cross-validation.

Run:
    python grid_search_cv.py
"""
import math
import re
from collections import Counter, defaultdict

DATA = [
    ("good fun movie", "pos"), ("wonderful and delightful", "pos"),
    ("amazing story and acting", "pos"), ("great enjoyable film", "pos"),
    ("brilliant and fun", "pos"), ("excellent acting", "pos"),
    ("bad boring movie", "neg"), ("awful and dull", "neg"),
    ("terrible story and acting", "neg"), ("weak disappointing film", "neg"),
    ("horrible and boring", "neg"), ("poor acting", "neg"),
]
GRID = [0.01, 0.1, 1.0, 10.0]
FOLDS = 3


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def train(data, smoothing):
    counts = defaultdict(Counter)
    priors = Counter()
    vocabulary = set()
    for text, label in data:
        tokens = tokenize(text)
        counts[label].update(tokens)
        priors[label] += 1
        vocabulary.update(tokens)
    total = len(data)
    table = {}
    for label in counts:
        total_words = sum(counts[label].values())
        table[label] = {
            "prior": math.log(priors[label] / total),
            "log": {word: math.log((counts[label][word] + smoothing) / (total_words + smoothing * len(vocabulary)))
                    for word in vocabulary},
        }
    return table


def predict(text, table):
    scores = {label: info["prior"] + sum(info["log"].get(token, math.log(1e-9)) for token in tokenize(text))
              for label, info in table.items()}
    return max(scores, key=scores.get)


def cross_validate(data, smoothing, folds=FOLDS):
    scores = []
    size = len(data)
    for fold in range(folds):
        test = [data[index] for index in range(size) if index % folds == fold]
        train_set = [data[index] for index in range(size) if index % folds != fold]
        table = train(train_set, smoothing)
        correct = sum(predict(text, table) == label for text, label in test)
        scores.append(correct / len(test))
    return scores


def main():
    results = []
    for smoothing in GRID:
        scores = cross_validate(DATA, smoothing)
        mean = sum(scores) / len(scores)
        results.append((mean, smoothing, scores))
        print(f"smoothing={smoothing:<5} fold scores={[round(s, 3) for s in scores]} mean={mean:.3f}")
    best_mean, best_smoothing, _ = max(results)
    print(f"Best smoothing={best_smoothing} mean accuracy={best_mean:.3f}")
    return results


if __name__ == "__main__":
    main()
