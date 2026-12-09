"""Normal 18 - Rule-Based Lemmatisation

Map inflected words to a dictionary-style base form.

Run:
    python lemmatize_rules.py
"""
SENTENCE = "The children were running and the mice were eating better apples"
IRREGULAR = {
    "children": "child", "mice": "mouse", "were": "be", "was": "be",
    "running": "run", "better": "good", "best": "good", "ate": "eat",
    "geese": "goose", "men": "man", "women": "woman", "went": "go",
}


def lemmatize(word):
    word = word.lower()
    if word in IRREGULAR:
        return IRREGULAR[word]
    if word.endswith("ies") and len(word) > 4:
        return word[:-3] + "y"
    if word.endswith("es") and len(word) > 3:
        return word[:-2]
    if word.endswith("s") and not word.endswith("ss") and len(word) > 3:
        return word[:-1]
    if word.endswith("ing") and len(word) > 5:
        return word[:-3]
    if word.endswith("ed") and len(word) > 4:
        return word[:-2]
    return word


def main():
    tokens = SENTENCE.lower().split()
    for token in tokens:
        print(f"{token:<10} -> {lemmatize(token)}")
    return [lemmatize(token) for token in tokens]


if __name__ == "__main__":
    main()
