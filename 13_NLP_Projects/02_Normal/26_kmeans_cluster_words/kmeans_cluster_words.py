"""Normal 26 - Cluster Words with k-Means

Group word vectors into k clusters with a tiny numpy k-means.

Run:
    python kmeans_cluster_words.py
"""
import numpy as np

CORPUS = [
    "cat drinks milk", "dog drinks water", "cat eats fish", "dog eats meat",
    "mouse eats cheese", "cat chases mouse", "dog chases cat", "mouse likes cheese",
    "cat likes milk", "dog likes water", "mouse likes cheese", "cat eats meat",
    "car drives road", "bus drives road", "car uses fuel", "bus uses fuel",
    "train uses track", "car parks garage", "bus stops station", "train stops station",
]
VOCABULARY = sorted({word for sentence in CORPUS for word in sentence.split()})


def embeddings(corpus, vocabulary, window=2):
    index = {word: position for position, word in enumerate(vocabulary)}
    counts = np.zeros((len(vocabulary), len(vocabulary)))
    for sentence in corpus:
        words = sentence.split()
        for position, word in enumerate(words):
            for offset in range(1, window + 1):
                for neighbour in (position - offset, position + offset):
                    if 0 <= neighbour < len(words):
                        counts[index[word], index[words[neighbour]]] += 1
    total, rows, columns = counts.sum(), counts.sum(1, keepdims=True), counts.sum(0, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        ppmi = np.maximum(np.log2((counts * total) / (rows * columns)), 0)
    ppmi[~np.isfinite(ppmi)] = 0
    u, s, _ = np.linalg.svd(ppmi, full_matrices=False)
    return u[:, :2] * s[:2]


def kmeans(points, k=3, iterations=25, seed=0):
    rng = np.random.default_rng(seed)
    centres = points[rng.choice(len(points), k, replace=False)]
    labels = np.zeros(len(points), dtype=int)
    for _ in range(iterations):
        distances = ((points[:, None, :] - centres[None, :, :]) ** 2).sum(axis=2)
        labels = distances.argmin(axis=1)
        new_centres = np.array([points[labels == cluster].mean(axis=0) if np.any(labels == cluster)
                                else centres[cluster] for cluster in range(k)])
        if np.allclose(new_centres, centres):
            break
        centres = new_centres
    return labels, centres


def main():
    points = embeddings(CORPUS, VOCABULARY)
    labels, centres = kmeans(points)
    for cluster in range(3):
        words = [word for word, label in zip(VOCABULARY, labels) if label == cluster]
        print(f"Cluster {cluster}: {words}")
    print("Centres:")
    for centre in centres:
        print(" ", np.round(centre, 3))
    return labels


if __name__ == "__main__":
    main()
