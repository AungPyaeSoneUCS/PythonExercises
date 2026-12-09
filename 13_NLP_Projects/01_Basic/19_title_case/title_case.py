"""Basic 19 - Title Case Headlines

Turn a sentence into headline-style title case.

Run:
    python title_case.py
"""
TEXT = "the rise of natural language processing in modern software"
SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "in", "nor",
         "of", "on", "or", "per", "the", "to", "up", "via", "vs"}


def title_case(text):
    words = text.lower().split()
    result = []
    for index, word in enumerate(words):
        if index not in (0, len(words) - 1) and word in SMALL:
            result.append(word)
        else:
            result.append(word.capitalize())
    return " ".join(result)


def main(text=None):
    text = text or TEXT
    print("Input :", text)
    print("Title :", title_case(text))
    return title_case(text)


if __name__ == "__main__":
    main()
