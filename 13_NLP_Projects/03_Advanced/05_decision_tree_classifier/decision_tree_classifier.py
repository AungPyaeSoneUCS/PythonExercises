"""Advanced 05 - Decision Tree Text Classifier

Grow a small decision tree using information gain.

Run:
    python decision_tree_classifier.py
"""
import math
import re
from collections import Counter

DATA = [
    ("great fun movie", "pos"), ("wonderful film", "pos"), ("amazing story", "pos"),
    ("loved it", "pos"), ("fun and great", "pos"),
    ("terrible boring film", "neg"), ("awful story", "neg"), ("hated it", "neg"),
    ("waste of time", "neg"), ("boring and awful", "neg"),
]
TEST = [("great story", "pos"), ("boring waste", "neg"), ("fun film", "pos"), ("hated film", "neg")]


def tokenize(text):
    return set(re.findall(r"[a-z]+", text.lower()))


def entropy(labels):
    counts = Counter(labels)
    total = len(labels)
    return -sum((count / total) * math.log2(count / total) for count in counts.values())


def majority(labels):
    return Counter(labels).most_common(1)[0][0]


def build(rows, features, depth=0, max_depth=3):
    labels = [label for _, label in rows]
    if len(set(labels)) == 1 or depth >= max_depth or not features:
        return majority(labels)
    base = entropy(labels)
    best_gain, best_feature = -1.0, None
    for feature in features:
        present = [label for tokens, label in rows if feature in tokens]
        absent = [label for tokens, label in rows if feature not in tokens]
        if not present or not absent:
            continue
        gain = base - (len(present) * entropy(present) + len(absent) * entropy(absent)) / len(rows)
        if gain > best_gain:
            best_gain, best_feature = gain, feature
    if best_feature is None or best_gain <= 0:
        return majority(labels)
    remaining = [f for f in features if f != best_feature]
    yes_rows = [(t, l) for t, l in rows if best_feature in t]
    no_rows = [(t, l) for t, l in rows if best_feature not in t]
    return {best_feature: (build(yes_rows, remaining, depth + 1, max_depth),
                           build(no_rows, remaining, depth + 1, max_depth)),
            "gain": round(best_gain, 3), "default": majority(labels)}


def predict(tree, tokens):
    while isinstance(tree, dict):
        feature = next(key for key in tree if key not in ("gain", "default"))
        tree = tree[feature][0] if feature in tokens else tree[feature][1]
    return tree


def show(tree, indent=0):
    pad = "  " * indent
    if not isinstance(tree, dict):
        print(f"{pad}-> {tree}")
        return
    feature = next(key for key in tree if key not in ("gain", "default"))
    print(f"{pad}{feature}? (gain={tree['gain']})")
    print(f"{pad}  yes:")
    show(tree[feature][0], indent + 2)
    print(f"{pad}  no:")
    show(tree[feature][1], indent + 2)


def main():
    rows = [(tokenize(text), label) for text, label in DATA]
    features = sorted({token for tokens, _ in rows for token in tokens})
    tree = build(rows, features)
    print("Decision tree:")
    show(tree)
    correct = 0
    for text, expected in TEST:
        predicted = predict(tree, tokenize(text))
        correct += predicted == expected
        print(f"{text:<16} predicted={predicted:<4} expected={expected}")
    print("Accuracy:", round(correct / len(TEST), 3))
    return tree


if __name__ == "__main__":
    main()
