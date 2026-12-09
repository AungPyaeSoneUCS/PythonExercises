"""Basic 46 - Extract Name Initials

Turn a full name into neatly spaced initials.

Run:
    python initials.py
"""
NAME = "Ada Lovelace Byron"


def initials(name):
    parts = [part for part in name.replace("-", " ").split() if part]
    return ". ".join(part[0].upper() for part in parts) + "."


def main(text=None):
    name = text or NAME
    print("Name    :", name)
    print("Initials:", initials(name))
    return initials(name)


if __name__ == "__main__":
    main()
