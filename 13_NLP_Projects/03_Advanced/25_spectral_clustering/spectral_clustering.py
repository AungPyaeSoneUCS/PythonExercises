"""Advanced 25 - Spectral Clustering

Cluster words using the eigenvectors of a similarity graph.

Run:
    python spectral_clustering.py
"""
import numpy as np

CORPUS = [
    "cat drinks milk", "dog drinks water", "cat eats fish", "dog eats meat",
    "mouse eats cheese", "cat chases mouse", "dog chases cat",
    "car drives road", "bus drives road", "car uses fuel", "bus uses fuel",
    "train uses track", "car parks garage", "bus stops station",
]
K = 3
SIGMA = 0.6


def word_points(corpus, window=2):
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
    points = u[:, :3] * s[:3]
    return vocabulary, points / (np.linalg.norm(points, axis=1, keepdims=True) + 1e-9)


def kmeans(points, k=K, iterations=100, seed=1):
    rng = np.random.default_rng(seed)
    centres = points[rng.choice(len(points), k, replace=False)]
    labels = np.zeros(len(points), dtype=int)
    for _ in range(iterations):
        distances = ((points[:, None, :] - centres[None, :, :]) ** 2).sum(axis=2)
        labels = distances.argmin(axis=1)
        updated = np.array([points[labels == c].mean(axis=0) if np.any(labels == c) else centres[c]
                            for c in range(k)])
        if np.allclose(updated, centres):
            break
        centres = updated
    return labels


def main():
    vocabulary, points = word_points(CORPUS)
    distances = ((points[:, None, :] - points[None, :, :]) ** 2).sum(axis=2)
    similarity = np.exp(-distances / (2 * SIGMA ** 2))
    np.fill_diagonal(similarity, 0.0)
    degree = similarity.sum(axis=1)
    inverse_sqrt = np.diag(1 / np.sqrt(degree + 1e-9))
    laplacian = np.eye(len(points)) - inverse_sqrt @ similarity @ inverse_sqrt
    values, eigenvectors = np.linalg.eigh(laplacian)
    features = eigenvectors[:, :K]
    labels = kmeans(features)
    for cluster in range(K):
        print(f"Cluster {cluster}: {[word for word, label in zip(vocabulary, labels) if label == cluster]}")
    print("Smallest eigenvalues:", np.round(values[:K], 4))
    return labels


if __name__ == "__main__":
    main()
