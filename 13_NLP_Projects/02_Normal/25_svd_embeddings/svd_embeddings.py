"""Normal 25 - SVD Word Embeddings

Compress a PPMI matrix into two-dimensional word vectors.

Run:
    python svd_embeddings.py
"""
import math
import numpy as np

CORPUS = [
    "cat drinks milk", "dog drinks water", "cat eats fish", "dog eats meat",
    "mouse eats cheese", "cat chases mouse", "dog chases cat", "mouse likes cheese",
    "cat likes milk", "dog likes water", "mouse likes cheese", "cat eats meat",
]
VOCABULARY = sorted({word for sentence in CORPUS for word in sentence.split()})
WINDOW = 2


def ppmi_matrix(corpus, vocabulary, window=WINDOW):
    index = {word: position for position, word in enumerate(vocabulary)}
    counts = np.zeros((len(vocabulary), len(vocabulary)), dtype=float)
    for sentence in corpus:
        words = sentence.split()
        for position, word in enumerate(words):
            for offset in range(1, window + 1):
                for neighbour_position in (position - offset, position + offset):
                    if 0 <= neighbour_position < len(words):
                        counts[index[word], index[words[neighbour_position]]] += 1
    total = counts.sum()
    rows = counts.sum(axis=1, keepdims=True)
    columns = counts.sum(axis=0, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        values = np.log2((counts * total) / (rows * columns))
    values[~np.isfinite(values)] = 0.0
    return np.maximum(values, 0.0)


def main():
    matrix = ppmi_matrix(CORPUS, VOCABULARY)
    u, s, vt = np.linalg.svd(matrix, full_matrices=False)
    embeddings = u[:, :2] * s[:2]
    for word, vector in sorted(zip(VOCABULARY, embeddings), key=lambda item: item[1][0]):
        print(f"{word:<9} x={vector[0]:6.3f} y={vector[1]:6.3f}")
    print("Top singular values:", np.round(s[:3], 3))
    return embeddings


if __name__ == "__main__":
    main()
