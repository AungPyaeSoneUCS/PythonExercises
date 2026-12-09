"""Normal 27 - Nearest Neighbour Words

Find words with the most similar co-occurrence profiles.

Run:
    python nearest_neighbors_words.py
"""
import math
import numpy as np

CORPUS = [
    "cat drinks milk", "dog drinks water", "cat eats fish", "dog eats meat",
    "mouse eats cheese", "cat chases mouse", "dog chases cat", "mouse likes cheese",
    "cat likes milk", "dog likes water", "rabbit eats carrot", "rabbit likes carrot",
]
VOCABULARY = sorted({word for sentence in CORPUS for word in sentence.split()})


def ppmi(corpus, vocabulary, window=2):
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
        values = np.maximum(np.log2((counts * total) / (rows * columns)), 0)
    values[~np.isfinite(values)] = 0
    return values


def main():
    matrix = ppmi(CORPUS, VOCABULARY)
    query = "cat"
    query_vector = matrix[VOCABULARY.index(query)]
    scores = []
    for word, vector in zip(VOCABULARY, matrix):
        if word == query:
            continue
        denominator = np.linalg.norm(query_vector) * np.linalg.norm(vector)
        score = float(np.dot(query_vector, vector) / denominator) if denominator else 0.0
        scores.append((score, word))
    for score, word in sorted(scores, reverse=True)[:5]:
        print(f"{word:<9} {score:.3f}")
    return scores


if __name__ == "__main__":
    main()
