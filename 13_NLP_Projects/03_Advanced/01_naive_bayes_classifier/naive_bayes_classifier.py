"""Advanced 01 - Naive Bayes Text Classifier

Train a multinomial Naive Bayes model on labelled sentences.

Run:
    python naive_bayes_classifier.py
"""
import math
import re
from collections import Counter, defaultdict

TRAIN = [
    ("i love this movie", "pos"), ("great acting and a wonderful story", "pos"),
    ("what a delightful film", "pos"), ("the plot was brilliant", "pos"),
    ("i hated this movie", "neg"), ("terrible acting and a boring story", "neg"),
    ("what an awful film", "neg"), ("the plot was dull", "neg"),
    ("not good at all", "neg"), ("simply amazing and fun", "pos"),
]
TEST = [("a wonderful and fun movie", "pos"), ("boring and awful", "neg"),
        ("the acting was great", "pos"), ("i hated the dull plot", "neg")]


def tokenize(text):
    return re.findall(r"[a-z']+", text.lower())


class NaiveBayes:
    def __init__(self, smoothing=1.0):
        self.smoothing = smoothing
        self.priors = {}
        self.likelihoods = {}
        self.vocabulary = set()

    def fit(self, data):
        documents = [(tokenize(text), label) for text, label in data]
        for tokens, _ in documents:
            self.vocabulary.update(tokens)
        counts = defaultdict(Counter)
        labels = Counter()
        for tokens, label in documents:
            labels[label] += 1
            counts[label].update(tokens)
        self.priors = {label: count / len(documents) for label, count in labels.items()}
        size = len(self.vocabulary)
        for label in labels:
            total = sum(counts[label].values())
            self.likelihoods[label] = {
                word: (counts[label][word] + self.smoothing) / (total + self.smoothing * size)
                for word in self.vocabulary
            }
        return self

    def predict(self, text):
        tokens = tokenize(text) or [""]
        best_label, best_score = None, float("-inf")
        for label in self.priors:
            score = math.log(self.priors[label])
            for token in tokens:
                score += math.log(self.likelihoods[label].get(token, 1e-9))
            if score > best_score:
                best_label, best_score = label, score
        return best_label


def main():
    model = NaiveBayes().fit(TRAIN)
    print("Class priors:", {k: round(v, 3) for k, v in model.priors.items()})
    print("Vocabulary size:", len(model.vocabulary))
    correct = 0
    for text, expected in TEST:
        predicted = model.predict(text)
        correct += predicted == expected
        print(f"{text:<35} predicted={predicted:<4} expected={expected}")
    print("Accuracy:", round(correct / len(TEST), 3))
    return model


if __name__ == "__main__":
    main()
