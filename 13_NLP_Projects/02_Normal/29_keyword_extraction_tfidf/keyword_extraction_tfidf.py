"""Normal 29 - Keyword Extraction with TF-IDF

Pick the most distinctive keywords from one document.

Run:
    python keyword_extraction_tfidf.py
"""
import re
import math
from collections import Counter

TARGET = ("Natural language processing helps search engines understand queries. "
          "Search ranking depends on language models and clean text.")
BACKGROUND = [
    "database systems store rows and columns efficiently",
    "computer networks move packets between machines",
    "operating systems schedule processes and manage memory",
    "graphics software renders images and animations",
]


def tokens(text):
    return re.findall(r"[a-z]+", text.lower())


def main():
    documents = [tokens(TARGET)] + [tokens(text) for text in BACKGROUND]
    document_frequency = Counter()
    for document in documents:
        document_frequency.update(set(document))
    counts = Counter(documents[0])
    total = len(documents)
    scores = {}
    for term, count in counts.items():
        tf = count / len(documents[0])
        idf = math.log((1 + total) / (1 + document_frequency[term])) + 1
        scores[term] = tf * idf
    for term, score in sorted(scores.items(), key=lambda item: item[1], reverse=True)[:8]:
        print(f"{term:<12} {score:.3f}")
    return scores


if __name__ == "__main__":
    main()
