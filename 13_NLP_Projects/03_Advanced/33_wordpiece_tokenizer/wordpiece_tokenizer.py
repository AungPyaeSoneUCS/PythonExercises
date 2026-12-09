"""Advanced 33 - WordPiece Tokenizer

Segment words greedily using a subword vocabulary.

Run:
    python wordpiece_tokenizer.py
"""
VOCABULARY = {
    "natural", "language", "processing", "project", "projects", "python",
    "token", "tokens", "tokenize", "tokenizer", "model", "models", "learning",
    "un", "##want", "##ed", "##ing", "##er", "##ers", "##s", "##ize", "##izer",
    "play", "##ful", "##ness", "help", "##less", "##ly", "read", "##able",
}
WORDS = ["natural", "tokenizer", "unwanted", "playfulness", "helplessly",
         "readable", "language", "models", "pythonic"]


def tokenize(word):
    pieces = []
    start = 0
    while start < len(word):
        end = len(word)
        match = None
        while start < end:
            piece = word[start:end]
            candidate = piece if start == 0 else "##" + piece
            if candidate in VOCABULARY:
                match = candidate
                break
            end -= 1
        if match is None:
            pieces.append("[UNK]")
            start += 1
        else:
            pieces.append(match)
            start = end
    return pieces


def main():
    for word in WORDS:
        pieces = tokenize(word)
        print(f"{word:<14} -> {pieces}  ({len(pieces)} pieces)")
    recovered = "".join(piece.replace("##", "") for piece in tokenize("tokenizer"))
    print("Reconstructed 'tokenizer':", recovered)
    return tokenize


if __name__ == "__main__":
    main()
