"""Advanced 13 - Structured Perceptron Tagger

Train a sequence labeller with the structured perceptron.

Run:
    python structured_perceptron_tagger.py
"""
from collections import Counter
import random

TRAIN = [
    (["the", "dog", "runs"], ["DET", "NOUN", "VERB"]),
    (["the", "cat", "sleeps"], ["DET", "NOUN", "VERB"]),
    (["a", "dog", "sees", "the", "cat"], ["DET", "NOUN", "VERB", "DET", "NOUN"]),
    (["a", "cat", "sees", "a", "dog"], ["DET", "NOUN", "VERB", "DET", "NOUN"]),
    (["dogs", "run"], ["NOUN", "VERB"]),
    (["cats", "sleep"], ["NOUN", "VERB"]),
]
TAGS = ["DET", "NOUN", "VERB"]


def features(words, index, tag, previous):
    word = words[index]
    return [
        f"tag={tag}",
        f"word={word}|tag={tag}",
        f"prev={previous}|tag={tag}",
        f"prev={previous}",
        f"bias",
    ]


def decode(words, weights):
    score = [{tag: 0.0 for tag in TAGS} for _ in words]
    back = [{tag: None for tag in TAGS} for _ in words]
    for tag in TAGS:
        score[0][tag] = sum(weights[f] for f in features(words, 0, tag, "START"))
    for index in range(1, len(words)):
        for tag in TAGS:
            best_previous, best_score = None, float("-inf")
            for previous in TAGS:
                value = score[index - 1][previous] + sum(weights[f] for f in features(words, index, tag, previous))
                if value > best_score:
                    best_previous, best_score = previous, value
            score[index][tag] = best_score
            back[index][tag] = best_previous
    last = max(TAGS, key=lambda tag: score[-1][tag])
    path = [last]
    for index in range(len(words) - 1, 0, -1):
        path.append(back[index][path[-1]])
    return list(reversed(path))


def main():
    weights = Counter()
    rng = random.Random(5)
    data = TRAIN * 8
    rng.shuffle(data)
    for epoch in range(6):
        mistakes = 0
        for words, gold in data:
            predicted = decode(words, weights)
            if predicted != gold:
                mistakes += 1
                for index, (gold_tag, predicted_tag) in enumerate(zip(gold, predicted)):
                    previous_gold = gold[index - 1] if index else "START"
                    previous_predicted = predicted[index - 1] if index else "START"
                    for feature in features(words, index, gold_tag, previous_gold):
                        weights[feature] += 1
                    for feature in features(words, index, predicted_tag, previous_predicted):
                        weights[feature] -= 1
        print(f"epoch {epoch + 1}: mistakes={mistakes}")
    correct = total = 0
    for words, gold in TRAIN:
        predicted = decode(words, weights)
        correct += sum(a == b for a, b in zip(gold, predicted))
        total += len(gold)
        print(" ".join(f"{w}/{t}" for w, t in zip(words, predicted)))
    print("Token accuracy:", round(correct / total, 3))
    return weights


if __name__ == "__main__":
    main()
