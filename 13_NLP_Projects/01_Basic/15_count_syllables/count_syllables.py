"""Basic 15 - Estimate Syllable Counts

Estimate syllables per word with a vowel-group heuristic.

Run:
    python count_syllables.py
"""
import re

TEXT = ("Beautiful language carries complicated ideas with remarkable ease. "
        "Readers appreciate simple sentences and memorable examples.")


def syllables(word):
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    groups = re.findall(r"[aeiouy]+", word)
    count = len(groups)
    if word.endswith("e") and not word.endswith(("le", "ee")) and count > 1:
        count -= 1
    return max(1, count)


def main(text=None):
    words = re.findall(r"[A-Za-z]+", text or TEXT)
    for word in words[:12]:
        print(f"{word:<15} {syllables(word)}")
    print("Total syllables:", sum(syllables(word) for word in words))
    print("Average:", round(sum(syllables(word) for word in words) / len(words), 2))
    return syllables


if __name__ == "__main__":
    main()
