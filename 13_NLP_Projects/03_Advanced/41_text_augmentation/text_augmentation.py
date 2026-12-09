"""Advanced 41 - Text Augmentation

Create training variants with synonym replacement and edits.

Run:
    python text_augmentation.py
"""
import random
import re

TEXT = "the quick brown fox jumps over the lazy dog"
THESAURUS = {
    "quick": ["fast", "swift", "rapid"], "brown": ["tan", "dark"],
    "jumps": ["leaps", "hops", "springs"], "lazy": ["idle", "sleepy"],
    "dog": ["hound", "canine"], "big": ["large", "huge"],
}
SEED = 5


def synonym_replacement(words, rng, limit=2):
    result = words[:]
    indices = [i for i, word in enumerate(result) if word in THESAURUS]
    rng.shuffle(indices)
    for index in indices[:limit]:
        result[index] = rng.choice(THESAURUS[result[index]])
    return result


def random_swap(words, rng, swaps=2):
    result = words[:]
    for _ in range(swaps):
        if len(result) < 2:
            break
        i, j = rng.sample(range(len(result)), 2)
        result[i], result[j] = result[j], result[i]
    return result


def random_deletion(words, rng, probability=0.15):
    kept = [word for word in words if rng.random() > probability]
    return kept or [rng.choice(words)]


def main():
    rng = random.Random(SEED)
    words = re.findall(r"[a-z]+", TEXT.lower())
    print("Original      :", " ".join(words))
    print("Synonyms      :", " ".join(synonym_replacement(words, rng)))
    print("Word swap     :", " ".join(random_swap(words, rng)))
    print("Deletion      :", " ".join(random_deletion(words, rng)))
    for index in range(3):
        variant = synonym_replacement(words, random.Random(index))
        variant = random_swap(variant, random.Random(index + 10))
        print(f"Combined {index + 1}    :", " ".join(variant))
    return words


if __name__ == "__main__":
    main()
