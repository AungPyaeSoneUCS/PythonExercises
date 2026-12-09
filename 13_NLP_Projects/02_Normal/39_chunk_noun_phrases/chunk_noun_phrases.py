"""Normal 39 - Chunk Noun Phrases

Group determiners, adjectives and nouns into phrases.

Run:
    python chunk_noun_phrases.py
"""
import re

SENTENCE = "The quick brown fox chased a small rabbit near the old wooden bridge"
DETERMINERS = {"the", "a", "an", "this", "that"}
ADJECTIVES = {"quick", "brown", "small", "old", "wooden", "lazy"}
NOUNS = {"fox", "rabbit", "bridge", "dog", "cat", "house"}


def tag(word):
    if word in DETERMINERS:
        return "DET"
    if word in ADJECTIVES:
        return "ADJ"
    if word in NOUNS or word.endswith(("s", "es")):
        return "NOUN"
    return "OTHER"


def main():
    tokens = re.findall(r"[a-z]+", SENTENCE.lower())
    tags = [tag(token) for token in tokens]
    phrases = []
    current = []
    for token, label in zip(tokens, tags):
        if label in {"DET", "ADJ", "NOUN"}:
            if label == "DET" and current and any(tag == "NOUN" for tag in [x[1] for x in current]):
                phrases.append(current)
                current = []
            current.append((token, label))
        else:
            if current:
                phrases.append(current)
                current = []
    if current:
        phrases.append(current)
    for phrase in phrases:
        if any(label == "NOUN" for _, label in phrase):
            print(" ".join(token for token, _ in phrase))
    print("Phrases:", sum(1 for phrase in phrases if any(label == "NOUN" for _, label in phrase)))
    return phrases


if __name__ == "__main__":
    main()
