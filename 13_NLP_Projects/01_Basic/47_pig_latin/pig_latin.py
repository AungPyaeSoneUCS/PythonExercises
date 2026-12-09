"""Basic 47 - Translate to Pig Latin

Move a word's leading consonants to the end and add ay.

Run:
    python pig_latin.py
"""
import re

TEXT = "Natural language processing is fun"
VOWELS = set("aeiou")


def translate_word(word):
    match = re.match(r"([A-Za-z]+)(.*)", word)
    if not match:
        return word
    core, rest = match.groups()
    lower = core.lower()
    if lower[0] in VOWELS:
        result = lower + "way"
    else:
        index = 0
        while index < len(lower) and lower[index] not in VOWELS:
            index += 1
        result = (lower[index:] + lower[:index] + "ay") if index < len(lower) else lower + "ay"
    if core[0].isupper():
        result = result.capitalize()
    return result + rest


def main(text=None):
    text = text or TEXT
    translated = " ".join(translate_word(word) for word in text.split())
    print("English  :", text)
    print("Pig Latin:", translated)
    return translated


if __name__ == "__main__":
    main()
