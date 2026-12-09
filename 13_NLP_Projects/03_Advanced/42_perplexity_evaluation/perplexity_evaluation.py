"""Advanced 42 - Perplexity Evaluation

Compare unigram and bigram language models on held-out text.

Run:
    python perplexity_evaluation.py
"""
import math
import re
from collections import Counter

TRAIN = [
    "the cat sat on the mat", "the dog sat on the log",
    "the cat and the dog played", "a cat sat on a mat",
    "the dog and the cat slept", "the cat chased the dog",
]
TEST = ["the cat sat on the log", "the dog chased the cat", "a cat and a dog played"]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def train(corpus):
    unigrams = Counter()
    bigrams = Counter()
    vocabulary = set()
    for sentence in corpus:
        tokens = ["<s>"] + tokenize(sentence) + ["</s>"]
        vocabulary.update(tokens)
        unigrams.update(tokens)
        bigrams.update(zip(tokens, tokens[1:]))
    return unigrams, bigrams, vocabulary


def unigram_perplexity(sentences, model):
    unigrams, _, vocabulary = model
    total_log = 0.0
    tokens_seen = 0
    for sentence in sentences:
        for token in tokenize(sentence):
            total_log += math.log((unigrams[token] + 1) / (sum(unigrams.values()) + len(vocabulary)))
            tokens_seen += 1
    return math.exp(-total_log / tokens_seen)


def bigram_perplexity(sentences, model):
    unigrams, bigrams, vocabulary = model
    total_log = 0.0
    tokens_seen = 0
    for sentence in sentences:
        tokens = ["<s>"] + tokenize(sentence) + ["</s>"]
        for previous, word in zip(tokens, tokens[1:]):
            probability = (bigrams[(previous, word)] + 1) / (unigrams[previous] + len(vocabulary))
            total_log += math.log(probability)
            tokens_seen += 1
    return math.exp(-total_log / tokens_seen)


def main():
    model = train(TRAIN)
    print("Training vocabulary:", len(model[2]))
    for sentence in TEST:
        uni = unigram_perplexity([sentence], model)
        bi = bigram_perplexity([sentence], model)
        print(f"{sentence:<32} unigram={uni:6.2f} bigram={bi:6.2f}")
    print("Held-out unigram perplexity:", round(unigram_perplexity(TEST, model), 2))
    print("Held-out bigram perplexity :", round(bigram_perplexity(TEST, model), 2))
    return model


if __name__ == "__main__":
    main()
