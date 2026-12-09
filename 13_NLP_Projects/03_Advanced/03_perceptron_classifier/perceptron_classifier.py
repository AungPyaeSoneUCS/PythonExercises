"""Advanced 03 - Perceptron Text Classifier

Implement the classic mistake-driven perceptron for text.

Run:
    python perceptron_classifier.py
"""
import re

TRAIN = [
    ("good great excellent", 1), ("wonderful amazing love", 1), ("fun happy brilliant", 1),
    ("bad awful terrible", -1), ("boring dull hate", -1), ("sad angry horrible", -1),
    ("good fun", 1), ("awful boring", -1),
]
TEST = [("great happy", 1), ("terrible sad", -1), ("excellent love", 1), ("dull horrible", -1)]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def vectorize(text, vocabulary):
    tokens = set(tokenize(text))
    return {term: 1.0 for term in vocabulary if term in tokens}


def train(data, vocabulary, epochs=10, learning_rate=1.0):
    weights = {term: 0.0 for term in vocabulary}
    bias = 0.0
    mistakes_per_epoch = []
    for _ in range(epochs):
        mistakes = 0
        for text, label in data:
            features = vectorize(text, vocabulary)
            score = sum(weights[term] * value for term, value in features.items()) + bias
            predicted = 1 if score >= 0 else -1
            if predicted != label:
                mistakes += 1
                for term, value in features.items():
                    weights[term] += learning_rate * label * value
                bias += learning_rate * label
        mistakes_per_epoch.append(mistakes)
    return weights, bias, mistakes_per_epoch


def main():
    vocabulary = sorted({token for text, _ in TRAIN for token in tokenize(text)})
    weights, bias, mistakes = train(TRAIN, vocabulary)
    print("Vocabulary size:", len(vocabulary))
    print("Mistakes per epoch:", mistakes)
    positive = sorted(weights.items(), key=lambda item: item[1], reverse=True)[:3]
    negative = sorted(weights.items(), key=lambda item: item[1])[:3]
    print("Strong positive words:", positive)
    print("Strong negative words:", negative)
    correct = 0
    for text, label in TEST:
        features = vectorize(text, vocabulary)
        score = sum(weights[term] * value for term, value in features.items()) + bias
        predicted = 1 if score >= 0 else -1
        correct += predicted == label
        print(f"{text:<18} score={score:+.1f} predicted={predicted} expected={label}")
    print("Accuracy:", round(correct / len(TEST), 3))
    return weights


if __name__ == "__main__":
    main()
