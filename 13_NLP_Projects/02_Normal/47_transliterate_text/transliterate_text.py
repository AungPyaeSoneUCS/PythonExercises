"""Normal 47 - Transliterate Accented Text

Convert accented characters to plain ASCII equivalents.

Run:
    python transliterate_text.py
"""
import unicodedata

TEXT = "Café naïve résumé — Straße, Æsir, smørrebrød, déjà vu"
SPECIAL = {"ß": "ss", "æ": "ae", "Æ": "AE", "ø": "o", "Ø": "O", "œ": "oe", "Œ": "OE"}


def transliterate(text):
    for source, target in SPECIAL.items():
        text = text.replace(source, target)
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def main():
    result = transliterate(TEXT)
    print("Original:", TEXT)
    print("ASCII   :", result)
    print("Still non-ASCII:", [char for char in result if ord(char) > 127])
    return result


if __name__ == "__main__":
    main()
