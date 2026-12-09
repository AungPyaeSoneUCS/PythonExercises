"""Basic 31 - Find Phone Numbers

Detect phone numbers written with spaces, dashes or a prefix.

Run:
    python find_phone_numbers.py
"""
import re

TEXT = ("Call +1 555 123 4567 for support, or ring 09-123-456-789. "
        "The old number 5551234567 is still listed in the archive.")

PATTERN = re.compile(r"\+?\d[\d\s-]{7,}\d")


def find_phones(text):
    return [match.strip() for match in PATTERN.findall(text)]


def main(text=None):
    phones = find_phones(text or TEXT)
    for phone in phones:
        digits = re.sub(r"\D", "", phone)
        print(f"{phone:<20} digits={digits}")
    print("Count:", len(phones))
    return phones


if __name__ == "__main__":
    main()
