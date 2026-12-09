"""Advanced 38 - k-Fold Cross-Validation

Evaluate a text classifier across several train-test splits.

Run:
    python cross_validation.py
"""
import math
import random
import re
from collections import Counter, defaultdict

DATA = [
    ("good fun movie", "pos"), ("wonderful and delightful", "pos"),
    ("amazing story and acting", "pos"), ("great enjoyable film", "pos"),
    ("brilliant and fun", "pos"), ("excellent acting", "pos"),
    ("bad boring movie", "neg"), ("awful and dull", "neg"),
    ("terrible story and acting", "neg"), ("weak disappointing film", "neg"),
    ("horrible and boring", "neg"), ("poor acting", "neg"),
    ("happy and bright", "pos"), ("sad and dark", "neg"),
]
FOLDS = 4


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def train(data):
    counts = defaultdict(Counter)
    priors = Counter()
    vocabulary = set()
    for text, label in data:
        tokens = tokenize(text)
        counts[label].update(tokens)
        priors[label] += 1
        vocabulary.update(tokens)
    table = {}
    for label in counts:
        total = sum(counts[label].values())
        table[label] = {
            "prior": math.log(priors[label] / len(data)),
            "log": {word: math.log((counts[label][word] + 1) / (total + len(vocabulary))) for word in vocabulary},
        }
    return table


def predict(text, table):
    scores = {label: info["prior"] + sum(info["log"].get(token, math.log(1e-9)) for token in tokenize(text))
              for label, info in table.items()}
    return max(scores, key=scores.get)


def main():
    rng = random.Random(7)
    data = DATA[:]
    rng.shuffle(data)
    fold_size = len(data) // FOLDS
    scores = []
    for fold in range(FOLDS):
        start = fold * fold_size
        end = len(data) if fold == FOLDS - 1 else start + fold_size
        test = data[start:end]
        train_set = data[:start] + data[end:]
        table = train(train_set)
        correct = sum(predict(text, table) == label for text, label in test)
        score = correct / len(test)
        scores.append(score)
        print(f"Fold {fold + 1}: train={len(train_set)} test={len(test)} accuracy={score:.3f}")
    mean = sum(scores) / len(scores)
    variance = sum((score - mean) ** 2 for score in scores) / len(scores)
    print(f"Mean accuracy={mean:.3f} std={variance ** 0.5:.3f}")
    return scores


if __name__ == "__main__":
    main()
