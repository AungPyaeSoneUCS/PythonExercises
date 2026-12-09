"""Advanced 21 - NMF Topic Model

Factorise a TF-IDF matrix to reveal topic words.

Run:
    python nmf_topic_model.py
"""
import numpy as np

DOCUMENTS = [
    "cat dog pet food water milk",
    "dog cat pet animal food water",
    "stock market price trading shares profit",
    "market trading shares price profit stock",
    "football team goal match player score",
    "team match goal player football score",
    "cat milk fish pet food",
    "stock shares profit trading market",
]
TOPICS = 3
ITERATIONS = 300


def tfidf_matrix(documents):
    tokenized = [document.split() for document in documents]
    vocabulary = sorted({word for document in tokenized for word in document})
    index = {word: position for position, word in enumerate(vocabulary)}
    matrix = np.zeros((len(documents), len(vocabulary)))
    for row, document in enumerate(tokenized):
        counts = {}
        for word in document:
            counts[word] = counts.get(word, 0) + 1
        for word, count in counts.items():
            matrix[row, index[word]] = count / len(document)
    document_frequency = (matrix > 0).sum(axis=0)
    idf = np.log((1 + len(documents)) / (1 + document_frequency)) + 1
    return vocabulary, matrix * idf


def main():
    vocabulary, matrix = tfidf_matrix(DOCUMENTS)
    rng = np.random.default_rng(3)
    w = rng.random((len(DOCUMENTS), TOPICS)) + 0.1
    h = rng.random((TOPICS, len(vocabulary))) + 0.1
    for _ in range(ITERATIONS):
        h *= (w.T @ matrix) / (w.T @ w @ h + 1e-9)
        w *= (matrix @ h.T) / (w @ h @ h.T + 1e-9)
    print("Topic words:")
    for topic in range(TOPICS):
        ranked = np.argsort(h[topic])[::-1][:6]
        print(f"  Topic {topic + 1}: " + ", ".join(vocabulary[index] for index in ranked))
    print("Document loadings:")
    for row in range(len(DOCUMENTS)):
        print(f"  doc {row + 1}: " + ", ".join(f"T{t + 1}={w[row, t]:.2f}" for t in range(TOPICS)))
    error = np.linalg.norm(matrix - w @ h)
    print("Reconstruction error:", round(float(error), 3))
    return w, h


if __name__ == "__main__":
    main()
