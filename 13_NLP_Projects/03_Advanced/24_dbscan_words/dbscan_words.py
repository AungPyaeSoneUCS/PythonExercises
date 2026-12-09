"""Advanced 24 - DBSCAN Word Clustering

Cluster word vectors by density and label outliers as noise.

Run:
    python dbscan_words.py
"""
import numpy as np

CORPUS = [
    "cat drinks milk", "dog drinks water", "cat eats fish", "dog eats meat",
    "mouse eats cheese", "cat chases mouse", "dog chases cat",
    "car drives road", "bus drives road", "car uses fuel", "bus uses fuel",
    "train uses track", "car parks garage", "bus stops station",
]
EPS = 0.18
MIN_SAMPLES = 2


def vectors(corpus, window=2):
    vocabulary = sorted({word for sentence in corpus for word in sentence.split()})
    index = {word: position for position, word in enumerate(vocabulary)}
    counts = np.zeros((len(vocabulary), len(vocabulary)))
    for sentence in corpus:
        words = sentence.split()
        for position, word in enumerate(words):
            for offset in range(1, window + 1):
                for neighbour in (position - offset, position + offset):
                    if 0 <= neighbour < len(words):
                        counts[index[word], index[words[neighbour]]] += 1
    u, s, _ = np.linalg.svd(counts, full_matrices=False)
    points = u[:, :2] * s[:2]
    points = points / (np.linalg.norm(points, axis=1, keepdims=True) + 1e-9)
    return vocabulary, points


def dbscan(points, eps=EPS, min_samples=MIN_SAMPLES):
    labels = [-1] * len(points)
    cluster = 0
    for index in range(len(points)):
        if labels[index] != -1:
            continue
        neighbours = [j for j in range(len(points)) if np.linalg.norm(points[index] - points[j]) <= eps]
        if len(neighbours) < min_samples:
            continue
        labels[index] = cluster
        queue = list(neighbours)
        while queue:
            current = queue.pop()
            if labels[current] == -1 and len([j for j in range(len(points)) if np.linalg.norm(points[current] - points[j]) <= eps]) >= min_samples:
                labels[current] = cluster
                queue.extend(j for j in neighbours if labels[j] == -1)
        cluster += 1
    return labels


def main():
    vocabulary, points = vectors(CORPUS)
    labels = dbscan(points)
    for cluster in sorted(set(labels)):
        members = [word for word, label in zip(vocabulary, labels) if label == cluster]
        name = "noise" if cluster == -1 else f"cluster {cluster}"
        print(f"{name}: {members}")
    print("Clusters:", len(set(labels) - {-1}), " Noise points:", labels.count(-1))
    return labels


if __name__ == "__main__":
    main()
