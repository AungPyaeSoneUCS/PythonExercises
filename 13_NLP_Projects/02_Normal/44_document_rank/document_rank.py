"""Normal 44 - Rank Documents for a Query

Score a small document collection against a search query.

Run:
    python document_rank.py
"""
import re
import math
from collections import Counter

DOCUMENTS = [
    "natural language processing helps computers understand text",
    "computer vision helps computers understand images",
    "language models predict the next token in a sentence",
    "search engines rank documents using query relevance",
]
QUERY = "language model search"


def tfidf(documents):
    tokenized = [re.findall(r"[a-z]+", document.lower()) for document in documents]
    df = Counter()
    for tokens in tokenized:
        df.update(set(tokens))
    vectors = []
    for tokens in tokenized:
        counts = Counter(tokens)
        vector = {}
        for term, count in counts.items():
            idf = math.log((1 + len(documents)) / (1 + df[term])) + 1
            vector[term] = (count / len(tokens)) * idf
        vectors.append(vector)
    return tokenized, vectors


def cosine(a, b):
    keys = set(a) | set(b)
    dot = sum(a.get(key, 0) * b.get(key, 0) for key in keys)
    norm_a = math.sqrt(sum(value * value for value in a.values()))
    norm_b = math.sqrt(sum(value * value for value in b.values()))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0


def main():
    tokenized, vectors = tfidf(list(DOCUMENTS) + [QUERY])
    query_vector = vectors[-1]
    scores = [(cosine(vector, query_vector), index) for index, vector in enumerate(vectors[:-1])]
    for score, index in sorted(scores, reverse=True):
        print(f"{score:.4f}  Document {index + 1}: {DOCUMENTS[index]}")
    return scores


if __name__ == "__main__":
    main()
