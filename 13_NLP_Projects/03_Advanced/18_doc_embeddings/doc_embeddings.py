"""Advanced 18 - Document Embeddings

Average word vectors into a vector for each document.

Run:
    python doc_embeddings.py
"""
import numpy as np

CORPUS = [
    "cat drinks milk and eats fish",
    "dog drinks water and eats meat",
    "cat and dog are common pets",
    "car drives on the road",
    "bus drives on the road",
    "car and bus are vehicles",
    "plane flies in the sky",
    "boat sails on the water",
]
DOCUMENTS = {
    "pets": "a cat and a dog are pets that eat food and drink water",
    "vehicles": "a car and a bus drive on the road",
    "travel": "a plane flies and a boat sails",
    "mixed": "the cat sleeps while the car drives",
}
WINDOW = 2


def word_vectors(sentences):
    vocabulary = sorted({word for sentence in sentences for word in sentence.split()})
    index = {word: position for position, word in enumerate(vocabulary)}
    counts = np.zeros((len(vocabulary), len(vocabulary)))
    for sentence in sentences:
        words = sentence.split()
        for position, word in enumerate(words):
            for offset in range(1, WINDOW + 1):
                for neighbour in (position - offset, position + offset):
                    if 0 <= neighbour < len(words):
                        counts[index[word], index[words[neighbour]]] += 1
    u, s, _ = np.linalg.svd(counts, full_matrices=False)
    return vocabulary, index, u[:, :3] * s[:3]


def document_vector(text, index, vectors):
    selected = [vectors[index[word]] for word in text.split() if word in index]
    return np.mean(selected, axis=0) if selected else np.zeros(vectors.shape[1])


def cosine(a, b):
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    return float(np.dot(a, b) / denominator) if denominator else 0.0


def main():
    vocabulary, index, vectors = word_vectors(CORPUS)
    print("Vocabulary:", len(vocabulary))
    embedded = {name: document_vector(text, index, vectors) for name, text in DOCUMENTS.items()}
    names = list(embedded)
    for i, first in enumerate(names):
        for second in names[i + 1:]:
            print(f"{first:<9} vs {second:<9} {cosine(embedded[first], embedded[second]):.3f}")
    return embedded


if __name__ == "__main__":
    main()
