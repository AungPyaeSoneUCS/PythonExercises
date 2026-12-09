"""Advanced 28 - Active Learning Simulation

Choose the most uncertain examples to label next.

Run:
    python active_learning.py
"""
import math
import re
from collections import Counter, defaultdict

POOL = [
    ("great fun movie", "pos"), ("wonderful and delightful", "pos"),
    ("amazing story and acting", "pos"), ("loved every minute", "pos"),
    ("brilliant and enjoyable", "pos"), ("excellent film", "pos"),
    ("terrible boring film", "neg"), ("awful dull story", "neg"),
    ("hated the acting", "neg"), ("waste of time", "neg"),
    ("weak and disappointing", "neg"), ("horrible movie", "neg"),
]
SEED = [0, 6]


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
    total = len(data)
    table = {}
    for label in counts:
        total_words = sum(counts[label].values())
        table[label] = {
            "prior": math.log(priors[label] / total),
            "log": {word: math.log((counts[label][word] + 1) / (total_words + len(vocabulary)))
                    for word in vocabulary},
        }
    return table, vocabulary


def probabilities(text, table):
    scores = {}
    for label, info in table.items():
        value = info["prior"]
        for token in tokenize(text):
            value += info["log"].get(token, math.log(1e-6))
        scores[label] = value
    top = max(scores.values())
    weights = {label: math.exp(value - top) for label, value in scores.items()}
    total = sum(weights.values())
    return {label: value / total for label, value in weights.items()}


def entropy(distribution):
    return -sum(value * math.log(value + 1e-12) for value in distribution.values())


def accuracy(table, pool):
    correct = sum(max(probabilities(text, table), key=probabilities(text, table).get) == label
                  for text, label in pool)
    return correct / len(pool)


def main():
    labelled = [POOL[index] for index in SEED]
    unlabelled = [index for index in range(len(POOL)) if index not in SEED]
    history = []
    while unlabelled:
        table, _ = train(labelled)
        scored = []
        for index in unlabelled:
            probs = probabilities(POOL[index][0], table)
            scored.append((entropy(probs), index))
        scored.sort(reverse=True)
        _, chosen = scored[0]
        labelled.append(POOL[chosen])
        unlabelled.remove(chosen)
        history.append((len(labelled), accuracy(table, POOL), POOL[chosen][0]))
    for size, acc, text in history:
        print(f"labelled={size:2d} accuracy={acc:.3f} queried={text}")
    return history


if __name__ == "__main__":
    main()
