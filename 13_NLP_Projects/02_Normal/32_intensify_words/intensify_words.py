"""Normal 32 - Weight Intensifiers

Boost or dampen sentiment with nearby intensifier words.

Run:
    python intensify_words.py
"""
import re

SENTENCES = ["the film was good", "the film was very good", "the film was slightly good",
             "the film was extremely bad", "the film was barely bad"]
LEXICON = {"good": 1.0, "bad": -1.0, "great": 1.5, "awful": -1.5}
BOOST = {"very": 1.6, "extremely": 2.0, "really": 1.4, "so": 1.3}
DAMPEN = {"slightly": 0.5, "barely": 0.3, "somewhat": 0.6}


def weighted_score(text):
    words = re.findall(r"[a-z]+", text.lower())
    total = 0.0
    for index, word in enumerate(words):
        if word in LEXICON:
            multiplier = 1.0
            if index and words[index - 1] in BOOST:
                multiplier = BOOST[words[index - 1]]
            elif index and words[index - 1] in DAMPEN:
                multiplier = DAMPEN[words[index - 1]]
            total += LEXICON[word] * multiplier
    return total


def main():
    for sentence in SENTENCES:
        print(f"{sentence:<35} score={weighted_score(sentence):+.2f}")
    return [weighted_score(sentence) for sentence in SENTENCES]


if __name__ == "__main__":
    main()
