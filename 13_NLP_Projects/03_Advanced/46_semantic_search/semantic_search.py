"""Advanced 46 - Semantic Search with LSA

Search documents in a reduced latent semantic space.

Run:
    python semantic_search.py
"""
import math
import re
import numpy as np
from collections import Counter

DOCUMENTS = [
    "the cat drinks milk and eats fish",
    "the dog drinks water and eats meat",
    "cars and buses drive on the road",
    "trains and planes carry many passengers",
    "language models learn from text data",
    "search engines rank documents for queries",
    "python is a popular programming language",
    "machine learning models need clean data",
]
QUERIES = ["pet food and drink", "vehicle transport", "text and search models"]
DIMENSIONS = 4


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def build_matrix(documents):
    tokenized = [tokenize(document) for document in documents]
    vocabulary = sorted({token for tokens in tokenized for token in tokens})
    index = {term: position for position, term in enumerate(vocabulary)}
    matrix = np.zeros((len(documents), len(vocabulary)))
    for row, tokens in enumerate(tokenized):
        counts = Counter(tokens)
        for term, count in counts.items():
            matrix[row, index[term]] = count / len(tokens)
    document_frequency = (matrix > 0).sum(axis=0)
    idf = np.log((1 + len(documents)) / (1 + document_frequency)) + 1
    return vocabulary, index, matrix * idf


def main():
    vocabulary, index, matrix = build_matrix(DOCUMENTS)
    u, s, vt = np.linalg.svd(matrix, full_matrices=False)
    documents = u[:, :DIMENSIONS] * s[:DIMENSIONS]
    for query in QUERIES:
        query_vector = np.zeros(len(vocabulary))
        for term in tokenize(query):
            if term in index:
                query_vector[index[term]] += 1
        projected = query_vector @ vt[:DIMENSIONS].T
        norms = np.linalg.norm(documents, axis=1) * (np.linalg.norm(projected) or 1e-9)
        scores = documents @ projected / norms
        ranking = np.argsort(scores)[::-1][:3]
        print("Query:", query)
        for rank in ranking:
            print(f"  {scores[rank]:.3f}  {DOCUMENTS[rank]}")
        print()
    print("Explained variance ratio:", np.round((s[:DIMENSIONS] ** 2) / np.sum(s ** 2), 3))
    return documents


if __name__ == "__main__":
    main()
