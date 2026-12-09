"""Advanced 45 - Retrieval Question Answering

Answer questions by retrieving the most relevant fact sentence.

Run:
    python retrieval_qa.py
"""
import math
import re
from collections import Counter

KNOWLEDGE = [
    "The Python programming language was created by Guido van Rossum.",
    "Natural language processing helps computers understand human language.",
    "Tokenization splits text into words or subword pieces.",
    "TF-IDF weights terms by how distinctive they are to a document.",
    "Word embeddings represent words as dense numeric vectors.",
    "The Transformer architecture uses self-attention instead of recurrence.",
    "BERT is a Transformer model trained with masked language modelling.",
    "Lemmatisation maps words to their dictionary base form.",
    "A confusion matrix summarises classification errors.",
    "Beam search keeps several candidate sequences while decoding.",
]
QUESTIONS = [
    "Who created Python?",
    "What does tokenization do?",
    "Which model uses masked language modelling?",
    "How do word embeddings represent words?",
    "What does beam search keep while decoding?",
]
STOPWORDS = {"the", "a", "an", "is", "was", "by", "of", "to", "in", "and", "does",
             "do", "which", "what", "who", "how", "uses", "use", "while", "are", "as"}


def tokenize(text):
    return [word for word in re.findall(r"[a-z]+", text.lower()) if word not in STOPWORDS]


def idf(facts):
    document_frequency = Counter()
    tokenized = [set(tokenize(fact)) for fact in facts]
    for tokens in tokenized:
        document_frequency.update(tokens)
    total = len(facts)
    return {term: math.log((1 + total) / (1 + count)) + 1 for term, count in document_frequency.items()}


def score(question, fact, weights):
    question_tokens = set(tokenize(question))
    fact_tokens = set(tokenize(fact))
    return sum(weights.get(term, 1.0) for term in question_tokens & fact_tokens)


def main():
    weights = idf(KNOWLEDGE)
    for question in QUESTIONS:
        ranked = sorted(((score(question, fact, weights), fact) for fact in KNOWLEDGE), reverse=True)
        best_score, best_fact = ranked[0]
        print("Q:", question)
        print(f"A: {best_fact}  (score={best_score:.2f})")
        print("   runner-up:", ranked[1][1])
        print()
    return weights


if __name__ == "__main__":
    main()
