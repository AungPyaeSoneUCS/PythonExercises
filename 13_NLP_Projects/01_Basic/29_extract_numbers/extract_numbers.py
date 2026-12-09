"""Basic 29 - Extract Numbers

Find integers and decimals in a paragraph.

Run:
    python extract_numbers.py
"""
import re

TEXT = ("The model reached 92.5 percent accuracy after 12 epochs, "
        "using 3 hidden layers and a learning rate of 0.001.")

PATTERN = re.compile(r"\d+(?:\.\d+)?")


def extract_numbers(text):
    return PATTERN.findall(text)


def main(text=None):
    raw = extract_numbers(text or TEXT)
    values = [float(item) for item in raw]
    print("Raw strings:", raw)
    print("Numbers   :", values)
    print("Sum       :", round(sum(values), 3))
    return values


if __name__ == "__main__":
    main()
