"""Normal 05 - TF-IDF Ranking

Score terms by how important they are to each document.

Run:
    python tf_idf.py
"""
import re
import math
from collections import Counter

DOCS = [
    "the cat sat on the mat and the cat slept",
    "the dog played in the park with another dog",
    "the cat and the dog became friends in the park",
]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def tf_idf(documents):
    tokenized = [tokenize(document) for document in documents]
    document_frequency = Counter()
    for tokens in tokenized:
        document_frequency.update(set(tokens))
    total = len(documents)
    scores = []
    for tokens in tokenized:
        counts = Counter(tokens)
        length = len(tokens)
        row = {}
        for term, count in counts.items():
            tf = count / length
            idf = math.log((1 + total) / (1 + document_frequency[term])) + 1
            row[term] = tf * idf
        scores.append(row)
    return scores


def main():
    scores = tf_idf(DOCS)
    for index, row in enumerate(scores, 1):
        ranked = sorted(row.items(), key=lambda item: item[1], reverse=True)[:5]
        print(f"Document {index}:")
        for term, score in ranked:
            print(f"  {term:<10} {score:.3f}")
    return scores


if __name__ == "__main__":
    main()
