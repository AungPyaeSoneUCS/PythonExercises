"""Advanced 04 - k-Nearest Neighbour Classifier

Classify text by the labels of its nearest vector neighbours.

Run:
    python knn_text_classifier.py
"""
import math
import re
from collections import Counter

TRAIN = [
    ("great fun movie", "pos"), ("wonderful delightful film", "pos"),
    ("amazing story and acting", "pos"), ("loved every minute", "pos"),
    ("terrible boring film", "neg"), ("awful dull story", "neg"),
    ("hated the acting", "neg"), ("waste of time", "neg"),
]
TEST = [("fun and delightful", "pos"), ("boring waste", "neg"),
        ("great acting", "pos"), ("awful film", "neg")]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def vector(text, vocabulary):
    tokens = Counter(tokenize(text))
    return [tokens.get(term, 0) for term in vocabulary]


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return dot / norm if norm else 0.0


def classify(text, vocabulary, vectors, k=3):
    query = vector(text, vocabulary)
    scored = [(cosine(query, item), label) for item, label in vectors]
    scored.sort(reverse=True)
    top = scored[:k]
    votes = Counter(label for _, label in top)
    return votes.most_common(1)[0][0], top


def main():
    vocabulary = sorted({token for text, _ in TRAIN for token in tokenize(text)})
    vectors = [(vector(text, vocabulary), label) for text, label in TRAIN]
    for text, expected in TEST:
        predicted, top = classify(text, vocabulary, vectors)
        print(f"{text:<22} predicted={predicted:<4} expected={expected}")
        for score, label in top:
            print(f"    {label:<4} {score:.3f}")
    return vectors


if __name__ == "__main__":
    main()
