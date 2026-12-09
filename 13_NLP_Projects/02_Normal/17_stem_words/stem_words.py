"""Normal 17 - Stem Words with Suffix Rules

Reduce related words to a shared stem with simple rules.

Run:
    python stem_words.py
"""
WORDS = ["learning", "learned", "learns", "processing", "processed", "processes",
         "language", "languages", "happiness", "happily", "running", "boxes"]

SUFFIXES = ["ingly", "edly", "ing", "ies", "es", "ed", "ly", "ment", "ness", "tion", "s"]


def stem(word):
    word = word.lower()
    if word.endswith("ies") and len(word) > 4:
        return word[:-3] + "y"
    for suffix in SUFFIXES:
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            word = word[:-len(suffix)]
            break
    if len(word) > 2 and word[-1] == word[-2] and word[-1] not in "aeiou":
        word = word[:-1]
    return word


def main():
    for word in WORDS:
        print(f"{word:<12} -> {stem(word)}")
    return {word: stem(word) for word in WORDS}


if __name__ == "__main__":
    main()
