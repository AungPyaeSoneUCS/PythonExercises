"""Advanced 44 - Template-Based Summarizer

Generate a short abstractive-style summary from keywords.

Run:
    python template_summarizer.py
"""
import math
import re
from collections import Counter

DOCUMENT = (
    "Natural language processing is used by search engines to understand queries. "
    "Search engines rank pages with language models and relevance signals. "
    "Language models learn patterns from text data and improve with evaluation. "
    "Evaluation measures whether a search result answers the user question. "
    "Modern search combines retrieval, ranking and language understanding."
)
BACKGROUND = [
    "database engines store rows and indexes",
    "operating systems schedule processes and memory",
    "computer graphics render images and animations",
]
STOPWORDS = {"the", "a", "an", "and", "or", "to", "of", "in", "on", "with", "is",
             "are", "was", "were", "by", "for", "from", "it", "this", "that", "as"}


def tokenize(text):
    return [word for word in re.findall(r"[a-z]+", text.lower()) if word not in STOPWORDS]


def main():
    tokens = tokenize(DOCUMENT)
    counts = Counter(tokens)
    background = [set(tokenize(text)) for text in BACKGROUND]
    scores = {}
    for term, count in counts.items():
        document_frequency = sum(term in document for document in background)
        idf = math.log((1 + len(background)) / (1 + document_frequency)) + 1
        scores[term] = count * idf
    keywords = [term for term, _ in sorted(scores.items(), key=lambda item: item[1], reverse=True)[:5]]
    sentences = [part.strip() for part in re.split(r"(?<=[.!?])\s+", DOCUMENT.strip()) if part.strip()]
    lead = sentences[0]
    summary = (f"This text is about {keywords[0]} and {keywords[1]}. "
               f"It highlights {keywords[2]}, {keywords[3]} and {keywords[4]}. "
               f"Key point: {lead}")
    print("Top keywords:", keywords)
    print("Lead sentence:", lead)
    print("\nGenerated summary:")
    print(summary)
    print("\nCompression:", round(len(summary) / len(DOCUMENT), 2), "of original length")
    return summary


if __name__ == "__main__":
    main()
