"""Normal 33 - Flesch Reading Ease

Score how easy a passage is to read.

Run:
    python readability_flesch.py
"""
import re

TEXT = ("Natural language processing is a field of computer science. "
        "It helps machines understand human language. Simple examples make "
        "the ideas easier to learn, and practice builds confidence.")


def syllables(word):
    word = re.sub(r"[^a-z]", "", word.lower())
    groups = re.findall(r"[aeiouy]+", word)
    count = len(groups)
    if word.endswith("e") and count > 1 and not word.endswith("le"):
        count -= 1
    return max(1, count)


def flesch(text):
    words = re.findall(r"[A-Za-z]+", text)
    sentences = [part for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part]
    total_syllables = sum(syllables(word) for word in words)
    return 206.835 - 1.015 * (len(words) / len(sentences)) - 84.6 * (total_syllables / len(words))


def main():
    score = flesch(TEXT)
    print("Words:", len(re.findall(r"[A-Za-z]+", TEXT)))
    print("Sentences:", len(re.split(r"(?<=[.!?])\s+", TEXT.strip())))
    print("Flesch reading ease:", round(score, 1))
    if score >= 70:
        print("Band: easy")
    elif score >= 50:
        print("Band: fairly difficult")
    else:
        print("Band: difficult")
    return score


if __name__ == "__main__":
    main()
