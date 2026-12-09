"""Advanced 19 - SIF Sentence Embeddings

Weight word vectors by frequency and remove the top principal component.

Run:
    python sentence_embeddings_sif.py
"""
import re
import numpy as np
from collections import Counter

CORPUS = [
    "the cat drinks milk and eats fish",
    "the dog drinks water and eats meat",
    "the mouse eats cheese and likes milk",
    "the cat chases the mouse",
    "the dog chases the cat",
    "a pet needs food and water",
]
SENTENCES = [
    "the cat drinks milk",
    "the dog drinks water",
    "the car drives on the road",
    "a pet needs food",
]
A = 1e-3


def tokens(text):
    return re.findall(r"[a-z]+", text.lower())


def word_vectors():
    words = [tokens(sentence) for sentence in CORPUS]
    vocabulary = sorted({word for sentence in words for word in sentence})
    index = {word: position for position, word in enumerate(vocabulary)}
    counts = np.zeros((len(vocabulary), len(vocabulary)))
    for sentence in words:
        for position, word in enumerate(sentence):
            for neighbour in (position - 1, position + 1):
                if 0 <= neighbour < len(sentence):
                    counts[index[word], index[sentence[neighbour]]] += 1
    u, s, _ = np.linalg.svd(counts, full_matrices=False)
    return vocabulary, index, u[:, :4] * s[:4]


def sif_vector(text, vocabulary, index, vectors, frequencies, total):
    selected = []
    for word in tokens(text):
        if word in index:
            weight = A / (A + frequencies[word] / total)
            selected.append(vectors[index[word]] * weight)
    return np.mean(selected, axis=0) if selected else np.zeros(vectors.shape[1])


def remove_first_component(matrix):
    if len(matrix) < 2:
        return matrix
    u, _, _ = np.linalg.svd(matrix, full_matrices=False)
    component = u[:, 0]
    return matrix - np.outer(matrix @ component, component)


def cosine(a, b):
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    return float(np.dot(a, b) / denominator) if denominator else 0.0


def main():
    vocabulary, index, vectors = word_vectors()
    frequencies = Counter(word for sentence in CORPUS for word in tokens(sentence))
    total = sum(frequencies.values())
    raw = np.array([sif_vector(text, vocabulary, index, vectors, frequencies, total) for text in SENTENCES])
    filtered = remove_first_component(raw)
    print("Sentence pairs (raw SIF / component removed):")
    for i in range(len(SENTENCES)):
        for j in range(i + 1, len(SENTENCES)):
            print(f"  {i}-{j}: {cosine(raw[i], raw[j]):.3f} / {cosine(filtered[i], filtered[j]):.3f}")
    for text, vector in zip(SENTENCES, filtered):
        print(f"{text:<30} -> {np.round(vector, 2)}")
    return filtered


if __name__ == "__main__":
    main()
