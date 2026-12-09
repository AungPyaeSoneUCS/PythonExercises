"""Basic 14 - Count Vowels and Consonants

Separate letters into vowels and consonants and count each group.

Run:
    python count_vowels_consonants.py
"""
TEXT = "Language is a bridge between minds, and every sentence is a small crossing."
VOWELS = set("aeiou")


def count_letters(text):
    vowels = sum(1 for char in text.lower() if char in VOWELS)
    consonants = sum(1 for char in text.lower() if char.isalpha() and char not in VOWELS)
    return vowels, consonants


def main(text=None):
    vowels, consonants = count_letters(text or TEXT)
    total = vowels + consonants
    print("Vowels:", vowels)
    print("Consonants:", consonants)
    print("Vowel share:", f"{100 * vowels / total:.1f}%")
    return {"vowels": vowels, "consonants": consonants}


if __name__ == "__main__":
    main()
