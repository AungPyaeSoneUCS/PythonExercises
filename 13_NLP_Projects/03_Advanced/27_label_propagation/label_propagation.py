"""Advanced 27 - Label Propagation

Spread labels through a similarity graph of documents.

Run:
    python label_propagation.py
"""
import re
from collections import Counter

DOCUMENTS = [
    "great fun movie with brilliant acting",
    "delightful film and amazing story",
    "loved the brilliant acting and fun",
    "hated the boring film with dull acting",
    "terrible movie and awful story",
    "hated the weak performances",
    "stock market prices rose today",
    "trading shares and market profit",
    "investors watch market prices",
]
LABELS = {0: "pos", 1: "pos", 3: "neg", 4: "neg", 6: "finance", 7: "finance"}
ITERATIONS = 30


def tokenize(text):
    return set(re.findall(r"[a-z]+", text.lower()))


def similarity(a, b):
    return len(a & b) / len(a | b)


def main():
    tokens = [tokenize(document) for document in DOCUMENTS]
    graph = [[similarity(tokens[i], tokens[j]) for j in range(len(DOCUMENTS))] for i in range(len(DOCUMENTS))]
    known = {index: Counter({label: 1.0}) for index, label in LABELS.items()}
    distributions = {}
    for index in range(len(DOCUMENTS)):
        if index in known:
            distributions[index] = Counter(known[index])
        else:
            distributions[index] = Counter({"pos": 0.34, "neg": 0.33, "finance": 0.33})
    for _ in range(ITERATIONS):
        updated = {}
        for index in range(len(DOCUMENTS)):
            if index in known:
                updated[index] = Counter(known[index])
                continue
            scores = Counter()
            for neighbour in range(len(DOCUMENTS)):
                if neighbour == index or graph[index][neighbour] == 0:
                    continue
                for label, value in distributions[neighbour].items():
                    scores[label] += graph[index][neighbour] * value
            total = sum(scores.values()) or 1
            updated[index] = Counter({label: value / total for label, value in scores.items()})
        distributions = updated
    for index, document in enumerate(DOCUMENTS):
        best = max(distributions[index], key=distributions[index].get)
        marker = "known" if index in LABELS else "predicted"
        print(f"{index}: {best:<8} ({marker:<9}) {document}")
    return distributions


if __name__ == "__main__":
    main()
