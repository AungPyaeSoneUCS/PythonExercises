"""Basic 33 - Mask Phone Numbers

Hide the middle digits of phone numbers.

Run:
    python mask_phone_numbers.py
"""
import re

TEXT = ("Call +1 555 123 4567 for support, or ring 09-123-456-789.")

PATTERN = re.compile(r"\+?\d[\d\s-]{7,}\d")


def mask_phone(match):
    digits = re.sub(r"\D", "", match.group(0))
    hidden = "*" * max(0, len(digits) - 4) + digits[-4:]
    return hidden


def mask_phones(text):
    return PATTERN.sub(mask_phone, text)


def main(text=None):
    text = text or TEXT
    masked = mask_phones(text)
    print("Original:", text)
    print("Masked  :", masked)
    return masked


if __name__ == "__main__":
    main()
