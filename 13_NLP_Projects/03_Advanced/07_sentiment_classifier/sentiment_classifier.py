"""Advanced 07 - Trained Sentiment Classifier

Train a sentiment model and inspect its class probabilities.

Run:
    python sentiment_classifier.py
"""
import math
import re
from collections import Counter, defaultdict

TRAIN = [
    ("i love it", "positive"), ("absolutely wonderful", "positive"),
    ("best purchase ever", "positive"), ("works perfectly and fast", "positive"),
    ("very happy with this", "positive"), ("great quality", "positive"),
    ("i hate it", "negative"), ("absolutely terrible", "negative"),
    ("worst purchase ever", "negative"), ("broken and slow", "negative"),
    ("very disappointed", "negative"), ("poor quality", "negative"),
]
TEST = ["this is wonderful and fast", "broken and disappointing",
        "love the great quality", "slow and terrible"]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def train(data, smoothing=1.0):
    counts = defaultdict(Counter)
    priors = Counter()
    vocabulary = set()
    for text, label in data:
        tokens = tokenize(text)
        counts[label].update(tokens)
        priors[label] += 1
        vocabulary.update(tokens)
    total = len(data)
    table = {}
    for label in counts:
        total_words = sum(counts[label].values())
        table[label] = {
            "prior": priors[label] / total,
            "words": {
                word: (counts[label][word] + smoothing) / (total_words + smoothing * len(vocabulary))
                for word in vocabulary
            },
        }
    return table, vocabulary


def probabilities(text, table):
    tokens = tokenize(text)
    scores = {}
    for label, info in table.items():
        score = math.log(info["prior"])
        for token in tokens:
            score += math.log(info["words"].get(token, 1e-8))
        scores[label] = score
    top = max(scores.values())
    weights = {label: math.exp(value - top) for label, value in scores.items()}
    normaliser = sum(weights.values())
    return {label: weight / normaliser for label, weight in weights.items()}


def main():
    table, vocabulary = train(TRAIN)
    print("Vocabulary size:", len(vocabulary))
    for text in TEST:
        probs = probabilities(text, table)
        label = max(probs, key=probs.get)
        detail = ", ".join(f"{name}={value:.3f}" for name, value in sorted(probs.items()))
        print(f"{text:<32} -> {label:<8} ({detail})")
    return table


if __name__ == "__main__":
    main()
