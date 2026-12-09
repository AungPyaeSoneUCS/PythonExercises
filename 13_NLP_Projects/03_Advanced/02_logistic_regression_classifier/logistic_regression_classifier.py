"""Advanced 02 - Logistic Regression Classifier

Train a logistic regression sentiment model with gradient descent.

Run:
    python logistic_regression_classifier.py
"""
import math
import re

TRAIN = [
    ("good great excellent", 1), ("wonderful amazing love", 1), ("fun happy brilliant", 1),
    ("nice pleasant enjoyable", 1), ("best superb delightful", 1),
    ("bad awful terrible", 0), ("boring dull hate", 0), ("sad angry horrible", 0),
    ("worst nasty disappointing", 0), ("poor weak annoying", 0),
]
TEST = [("great fun", 1), ("awful boring", 0), ("pleasant delight", 1), ("nasty horrible", 0)]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def sigmoid(value):
    if value >= 0:
        return 1 / (1 + math.exp(-value))
    factor = math.exp(value)
    return factor / (1 + factor)


def build_vocabulary(data):
    return sorted({token for text, _ in data for token in tokenize(text)})


def vectorize(text, vocabulary):
    tokens = set(tokenize(text))
    return [1.0 if term in tokens else 0.0 for term in vocabulary]


def train(data, vocabulary, learning_rate=0.3, epochs=300):
    rows = [(vectorize(text, vocabulary), label) for text, label in data]
    weights = [0.0] * len(vocabulary)
    bias = 0.0
    history = []
    for epoch in range(epochs):
        gradient = [0.0] * len(weights)
        bias_gradient = 0.0
        loss = 0.0
        for features, label in rows:
            prediction = sigmoid(sum(w * x for w, x in zip(weights, features)) + bias)
            error = prediction - label
            for index, value in enumerate(features):
                gradient[index] += error * value
            bias_gradient += error
            loss -= label * math.log(prediction + 1e-12) + (1 - label) * math.log(1 - prediction + 1e-12)
        scale = 1 / len(rows)
        weights = [w - learning_rate * scale * g for w, g in zip(weights, gradient)]
        bias -= learning_rate * scale * bias_gradient
        if epoch % 50 == 0 or epoch == epochs - 1:
            history.append((epoch, loss / len(rows)))
    return weights, bias, history


def main():
    vocabulary = build_vocabulary(TRAIN)
    weights, bias, history = train(TRAIN, vocabulary)
    print("Vocabulary size:", len(vocabulary))
    for epoch, loss in history:
        print(f"epoch {epoch:3d} loss={loss:.4f}")
    print("Top positive weights:")
    ranked = sorted(zip(vocabulary, weights), key=lambda item: item[1], reverse=True)
    for term, weight in ranked[:4]:
        print(f"  {term:<12} {weight:+.3f}")
    correct = 0
    for text, label in TEST:
        features = vectorize(text, vocabulary)
        probability = sigmoid(sum(w * x for w, x in zip(weights, features)) + bias)
        predicted = 1 if probability >= 0.5 else 0
        correct += predicted == label
        print(f"{text:<20} p={probability:.3f} predicted={predicted} expected={label}")
    print("Accuracy:", round(correct / len(TEST), 3))
    return weights


if __name__ == "__main__":
    main()
