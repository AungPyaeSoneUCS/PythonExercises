"""Advanced 08 - Bigram Language Model

Train a smoothed bigram model and score sentences.

Run:
    python bigram_language_model.py
"""
import math
import re
from collections import Counter

CORPUS = [
    "the cat sat on the mat",
    "the dog sat on the log",
    "the cat and the dog played",
    "a cat sat on a mat",
    "the dog and the cat slept",
]
TESTS = ["the cat sat on the mat", "the dog slept on the log", "a cat played"]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def train(corpus, smoothing=0.1):
    unigrams = Counter()
    bigrams = Counter()
    vocabulary = {"<s>", "</s>"}
    for sentence in corpus:
        tokens = ["<s>"] + tokenize(sentence) + ["</s>"]
        vocabulary.update(tokens)
        unigrams.update(tokens[:-1])
        bigrams.update(zip(tokens, tokens[1:]))
    return unigrams, bigrams, vocabulary, smoothing


def probability(previous, word, unigrams, bigrams, vocabulary, smoothing):
    return (bigrams[(previous, word)] + smoothing) / (unigrams[previous] + smoothing * len(vocabulary))


def score(sentence, model):
    unigrams, bigrams, vocabulary, smoothing = model
    tokens = ["<s>"] + tokenize(sentence) + ["</s>"]
    log_probability = 0.0
    for previous, word in zip(tokens, tokens[1:]):
        log_probability += math.log(probability(previous, word, unigrams, bigrams, vocabulary, smoothing))
    return log_probability, math.exp(-log_probability / (len(tokens) - 1))


def generate(model, start="<s>", limit=8, seed=7):
    import random
    unigrams, bigrams, vocabulary, smoothing = model
    rng = random.Random(seed)
    previous = start
    words = []
    for _ in range(limit):
        candidates = [(word, probability(previous, word, unigrams, bigrams, vocabulary, smoothing))
                      for word in vocabulary if word not in ("<s>",)]
        total = sum(weight for _, weight in candidates)
        pick = rng.random() * total
        running = 0.0
        for word, weight in candidates:
            running += weight
            if running >= pick:
                break
        if word == "</s>":
            break
        words.append(word)
        previous = word
    return " ".join(words)


def main():
    model = train(CORPUS)
    print("Vocabulary size:", len(model[2]))
    print("Most common bigrams:", model[1].most_common(5))
    for sentence in TESTS:
        log_probability, perplexity = score(sentence, model)
        print(f"{sentence:<32} logP={log_probability:7.2f} perplexity={perplexity:6.2f}")
    print("Generated:", generate(model))
    return model


if __name__ == "__main__":
    main()
