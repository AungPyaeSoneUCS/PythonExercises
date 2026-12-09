"""Normal 23 - Co-occurrence Matrix

Count how often words appear near each other in a corpus.

Run:
    python cooccurrence_matrix.py
"""
CORPUS = [
    "cat drinks milk", "dog drinks water", "cat eats fish", "dog eats meat",
    "mouse eats cheese", "cat chases mouse", "dog chases cat", "mouse likes cheese",
]
WINDOW = 2
VOCABULARY = sorted({word for sentence in CORPUS for word in sentence.split()})


def build_matrix(corpus, vocabulary, window=WINDOW):
    index = {word: position for position, word in enumerate(vocabulary)}
    matrix = [[0] * len(vocabulary) for _ in vocabulary]
    for sentence in corpus:
        words = sentence.split()
        for position, word in enumerate(words):
            for offset in range(1, window + 1):
                for neighbour_position in (position - offset, position + offset):
                    if 0 <= neighbour_position < len(words):
                        neighbour = words[neighbour_position]
                        matrix[index[word]][index[neighbour]] += 1
    return matrix


def main():
    matrix = build_matrix(CORPUS, VOCABULARY)
    print("Vocabulary:", VOCABULARY)
    for word, row in zip(VOCABULARY, matrix):
        print(f"{word:<9}", " ".join(f"{value:2d}" for value in row))
    return matrix


if __name__ == "__main__":
    main()
