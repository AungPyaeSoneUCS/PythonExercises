"""Basic 26 - Extract URLs

Find HTTP and HTTPS links inside free text.

Run:
    python extract_urls.py
"""
import re

TEXT = ("Read the docs at https://example.com/docs, then try "
        "http://localhost:8000/demo. More at https://nlp.example.org/guide.")

PATTERN = re.compile(r"https?://[^\s,;]+")


def extract_urls(text):
    found = PATTERN.findall(text)
    return sorted({url.rstrip(".") for url in found})


def main(text=None):
    urls = extract_urls(text or TEXT)
    print("URLs found:")
    for url in urls:
        print(" -", url)
    print("Count:", len(urls))
    return urls


if __name__ == "__main__":
    main()
