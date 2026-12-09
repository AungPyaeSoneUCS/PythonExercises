"""Normal 38 - Rule-Based POS Tagging

Assign parts of speech with lexicons and suffix rules.

Run:
    python pos_tag_rules.py
"""
import re

SENTENCE = "The quick brown foxes jumped over the lazy dogs and ran quickly"
DETERMINERS = {"the", "a", "an", "this", "that", "these", "those"}
PRONOUNS = {"i", "you", "he", "she", "it", "we", "they", "me", "him", "her", "us", "them"}
PREPOSITIONS = {"in", "on", "at", "over", "under", "with", "by", "for", "from", "to", "of"}
CONJUNCTIONS = {"and", "or", "but", "because", "while", "if", "although"}
VERBS = {"is", "are", "was", "were", "jumped", "ran", "runs", "jumps", "eat", "eats", "sleep", "sleeps"}
ADJECTIVE_SUFFIXES = ("ous", "ful", "ive", "able", "ible", "al", "ic", "less", "ish")


def tag(word):
    if word in DETERMINERS:
        return "DET"
    if word in PRONOUNS:
        return "PRON"
    if word in PREPOSITIONS:
        return "PREP"
    if word in CONJUNCTIONS:
        return "CONJ"
    if word in VERBS or word.endswith("ed") or word.endswith("ing"):
        return "VERB"
    if word.endswith("ly"):
        return "ADV"
    if word.endswith(ADJECTIVE_SUFFIXES):
        return "ADJ"
    if word.endswith(("s", "es")) and len(word) > 3:
        return "NOUN"
    return "NOUN"


def main():
    tokens = re.findall(r"[A-Za-z]+", SENTENCE)
    tagged = [(token, tag(token.lower())) for token in tokens]
    for token, label in tagged:
        print(f"{token:<10} {label}")
    return tagged


if __name__ == "__main__":
    main()
