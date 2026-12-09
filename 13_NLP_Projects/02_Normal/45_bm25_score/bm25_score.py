"""Normal 45 - BM25 Ranking

Rank documents with the BM25 retrieval formula.

Run:
    python bm25_score.py
"""
import re
import math
from collections import Counter

DOCUMENTS = [
    "the cat sat on the mat",
    "the dog played in the park with a ball",
    "a cat and a dog became friends in the park",
    "language models predict the next token",
]
QUERY = "cat park"
K1, B = 1.5, 0.75


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def bm25(documents, query, k1=K1, b=B):
    tokenized = [tokenize(document) for document in documents]
    lengths = [len(tokens) for tokens in tokenized]
    average = sum(lengths) / len(lengths)
    df = Counter()
    for tokens in tokenized:
        df.update(set(tokens))
    scores = []
    for tokens, length in zip(tokenized, lengths):
        counts = Counter(tokens)
        total = 0.0
        for term in tokenize(query):
            if term not in counts:
                continue
            idf = math.log(1 + (len(documents) - df[term] + 0.5) / (df[term] + 0.5))
            tf = counts[term]
            total += idf * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * length / average))
        scores.append(total)
    return scores


def main():
    scores = bm25(DOCUMENTS, QUERY)
    for score, document in sorted(zip(scores, DOCUMENTS), reverse=True):
        print(f"{score:.4f}  {document}")
    return scores


if __name__ == "__main__":
    main()
