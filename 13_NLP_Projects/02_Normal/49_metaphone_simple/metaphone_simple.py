"""Normal 49 - Simplified Metaphone

Encode words with a compact set of phonetic rewrite rules.

Run:
    python metaphone_simple.py
"""
WORDS = ["phone", "fone", "knight", "night", "science", "psychology", "though", "tough"]


def metaphone(word):
    word = "".join(char for char in word.upper() if char.isalpha())
    if not word:
        return ""
    replacements = [("PH", "F"), ("KN", "N"), ("WR", "R"), ("WH", "W"),
                    ("PS", "S"), ("GH", ""), ("CK", "K"), ("QU", "K"),
                    ("TH", "0"), ("SH", "X"), ("CH", "X")]
    for source, target in replacements:
        word = word.replace(source, target)
    vowels = set("AEIOU")
    result = [word[0]]
    for char in word[1:]:
        if char in vowels:
            continue
        if char in "BFPV":
            code = "P"
        elif char in "CGJKQSXZ":
            code = "K"
        elif char in "DT":
            code = "T"
        elif char in "MN":
            code = "N"
        elif char == "R":
            code = "R"
        elif char == "L":
            code = "L"
        else:
            continue
        if code != result[-1]:
            result.append(code)
    return "".join(result)[:6]


def main():
    for word in WORDS:
        print(f"{word:<12} {metaphone(word)}")
    return {word: metaphone(word) for word in WORDS}


if __name__ == "__main__":
    main()
