"""Basic 25 - Extract Email Addresses

Pull every email address out of a block of text.

Run:
    python extract_emails.py
"""
import re

TEXT = ("Contact ada@example.com or support+nlp@company.org. "
        "The old address help@example.com is no longer active. "
        "Sales: sales@shop.co.uk")

PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def extract_emails(text):
    return sorted({match.lower() for match in PATTERN.findall(text)})


def main(text=None):
    emails = extract_emails(text or TEXT)
    print("Emails found:", emails)
    print("Count:", len(emails))
    return emails


if __name__ == "__main__":
    main()
