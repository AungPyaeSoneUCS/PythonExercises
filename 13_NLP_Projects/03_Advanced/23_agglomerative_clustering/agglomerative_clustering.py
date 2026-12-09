"""Advanced 23 - Agglomerative Word Clustering

Merge the closest word clusters with average linkage.

Run:
    python agglomerative_clustering.py
"""
import math
from collections import Counter

CORPUS = [
    "cat drinks milk", "dog drinks water", "cat eats fish", "dog eats meat",
    "mouse eats cheese", "cat chases mouse", "dog chases cat",
    "car drives road", "bus drives road", "car uses fuel", "bus uses fuel",
    "train uses track", "car parks garage", "bus stops station",
]


def word_vectors(corpus, window=2):
    vocabulary = sorted({word for sentence in corpus for word in sentence.split()})
    vectors = {word: Counter() for word in vocabulary}
    for sentence in corpus:
        words = sentence.split()
        for position, word in enumerate(words):
            for offset in range(1, window + 1):
                for neighbour in (position - offset, position + offset):
                    if 0 <= neighbour < len(words):
                        vectors[word][words[neighbour]] += 1
    return vocabulary, vectors


def distance(a, b, vectors):
    keys = set(vectors[a]) | set(vectors[b])
    dot = sum(vectors[a][key] * vectors[b][key] for key in keys)
    norm_a = math.sqrt(sum(value * value for value in vectors[a].values()))
    norm_b = math.sqrt(sum(value * value for value in vectors[b].values()))
    return 1 - (dot / (norm_a * norm_b) if norm_a and norm_b else 0.0)


def average_link(first, second, vectors):
    return sum(distance(a, b, vectors) for a in first for b in second) / (len(first) * len(second))


def main():
    vocabulary, vectors = word_vectors(CORPUS)
    clusters = [{word} for word in vocabulary]
    merges = []
    while len(clusters) > 3:
        best = None
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                score = average_link(clusters[i], clusters[j], vectors)
                if best is None or score < best[0]:
                    best = (score, i, j)
        score, i, j = best
        merged = clusters[i] | clusters[j]
        merges.append((round(score, 3), sorted(merged)))
        clusters = [cluster for index, cluster in enumerate(clusters) if index not in (i, j)] + [merged]
    print("Final clusters:")
    for cluster in clusters:
        print("  ", sorted(cluster))
    print("Last merges:")
    for score, members in merges[-5:]:
        print(f"  {score:.3f}  {members}")
    return clusters


if __name__ == "__main__":
    main()
