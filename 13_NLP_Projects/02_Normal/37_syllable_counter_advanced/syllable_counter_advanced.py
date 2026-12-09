"""Normal 37 - Advanced Syllable Counter

Handle silent e, consonant-le and vowel groups more carefully.

Run:
    python syllable_counter_advanced.py
"""
import re

WORDS = ["language", "processing", "simple", "table", "rhythm", "beautiful",
         "science", "fire", "candle", "extraordinary"]


def syllables(word):
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    groups = re.findall(r"[aeiouy]+", word)
    count = len(groups)
    if word.endswith("e") and not word.endswith(("le", "ee", "ye")) and count > 1:
        count -= 1
    if word.endswith("le") and len(word) > 2 and word[-3] not in "aeiouy":
        count += 1
    return max(1, count)


def main():
    for word in WORDS:
        print(f"{word:<15} {syllables(word)}")
    print("Average:", round(sum(syllables(word) for word in WORDS) / len(WORDS), 2))
    return [syllables(word) for word in WORDS]


if __name__ == "__main__":
    main()
