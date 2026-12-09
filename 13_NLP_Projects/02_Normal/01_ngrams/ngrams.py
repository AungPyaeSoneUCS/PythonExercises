"""Normal 01 - Generate N-Grams

Turn a token list into unigrams, bigrams and trigrams.

Run:
    python ngrams.py
"""
import re

TEXT = "natural language processing makes text easier to analyse"


def ngrams(words, n):
    return list(zip(*(words[index:] for index in range(n))))


def main(text=None):
    words = re.findall(r"[a-z]+", (text or TEXT).lower())
    print("Tokens:", len(words))
    for n in (1, 2, 3):
        grams = ngrams(words, n)
        print(f"\n{n}-grams ({len(grams)}):")
        for gram in grams:
            print("  ", " ".join(gram))
    return ngrams(words, 2)


if __name__ == "__main__":
    main()
