"""Basic 32 - Mask Email Addresses

Redact email addresses before sharing text.

Run:
    python mask_emails.py
"""
import re

TEXT = ("Please email ada@example.com or support@company.org. "
        "The newsletter comes from news@updates.io every Friday.")

PATTERN = re.compile(r"([A-Za-z0-9._%+-]+)@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")


def mask_emails(text):
    return PATTERN.sub(lambda match: "*" * len(match.group(1)) + "@" + match.group(2), text)


def main(text=None):
    text = text or TEXT
    masked = mask_emails(text)
    print("Original:", text)
    print("Masked  :", masked)
    return masked


if __name__ == "__main__":
    main()
