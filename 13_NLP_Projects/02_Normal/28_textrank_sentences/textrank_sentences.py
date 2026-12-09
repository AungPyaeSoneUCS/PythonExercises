"""Normal 28 - TextRank Sentence Ranking

Rank sentences with a graph-based PageRank-style algorithm.

Run:
    python textrank_sentences.py
"""
import re
import numpy as np

TEXT = ("Natural language processing helps computers understand text. "
        "It combines linguistics with statistics and software engineering. "
        "Search engines use NLP to rank documents and answer questions. "
        "Chatbots use NLP to understand user requests. "
        "Machine translation uses NLP to convert between languages. "
        "Good NLP systems need clean data and careful evaluation.")

STOPWORDS = {"the", "a", "an", "and", "to", "of", "in", "with", "is", "are", "it", "use", "uses"}


def sentences(text):
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part.strip()]


def similarity(first, second):
    a = set(re.findall(r"[a-z]+", first.lower())) - STOPWORDS
    b = set(re.findall(r"[a-z]+", second.lower())) - STOPWORDS
    if not a or not b:
        return 0.0
    return len(a & b) / (len(a) + len(b))


def textrank(parts, damping=0.85, iterations=30):
    size = len(parts)
    matrix = np.array([[similarity(a, b) for b in parts] for a in parts])
    np.fill_diagonal(matrix, 0.0)
    totals = matrix.sum(axis=1, keepdims=True)
    transition = np.divide(matrix, totals, out=np.zeros_like(matrix), where=totals > 0)
    rank = np.full(size, 1.0 / size)
    for _ in range(iterations):
        rank = (1 - damping) / size + damping * transition.T @ rank
    return rank


def main():
    parts = sentences(TEXT)
    scores = textrank(parts)
    for index in np.argsort(scores)[::-1]:
        print(f"{scores[index]:.4f}  {parts[index]}")
    return scores


if __name__ == "__main__":
    main()
