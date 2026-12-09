"""Advanced 10 - Markov Chain Text Generator

Generate new sentences from an order-two Markov chain.

Run:
    python markov_text_generator.py
"""
import random
import re
from collections import defaultdict, Counter

CORPUS = (
    "the quiet river flows through the green valley. "
    "the green valley is full of quiet birds. "
    "birds sing in the morning and the river carries their songs. "
    "in the evening the valley is quiet again and the river flows on. "
    "a quiet river is a peaceful place to think."
)
ORDER = 2


def tokenize(text):
    return re.findall(r"[a-z']+|[.!?]", text.lower())


def build_chain(tokens, order=ORDER):
    chain = defaultdict(Counter)
    for index in range(len(tokens) - order):
        context = tuple(tokens[index:index + order])
        chain[context][tokens[index + order]] += 1
    return chain


def generate(chain, order=ORDER, limit=30, seed=3):
    rng = random.Random(seed)
    start = rng.choice(list(chain))
    words = list(start)
    context = start
    for _ in range(limit):
        if context not in chain:
            break
        options = list(chain[context].items())
        population = [word for word, _ in options]
        weights = [count for _, count in options]
        word = rng.choices(population, weights=weights, k=1)[0]
        words.append(word)
        context = tuple(words[-order:])
        if word in ".!?":
            break
    return " ".join(words).replace(" .", ".").replace(" !", "!").replace(" ?", "?")


def main():
    tokens = tokenize(CORPUS)
    chain = build_chain(tokens)
    print("Tokens:", len(tokens))
    print("Unique contexts:", len(chain))
    for seed in (1, 3, 11):
        print(f"Sample {seed}: {generate(chain, seed=seed)}")
    context = ("the", "quiet")
    print("Possible next words after", context, ":", dict(chain[context]))
    return chain


if __name__ == "__main__":
    main()
