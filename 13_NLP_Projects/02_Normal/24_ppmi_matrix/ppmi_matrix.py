"""Normal 24 - Positive PMI Matrix

Turn raw co-occurrence counts into positive association scores.

Run:
    python ppmi_matrix.py
"""
import math

CORPUS = [
    "cat drinks milk", "dog drinks water", "cat eats fish", "dog eats meat",
    "mouse eats cheese", "cat chases mouse", "dog chases cat", "mouse likes cheese",
]
WINDOW = 2
VOCABULARY = sorted({word for sentence in CORPUS for word in sentence.split()})


def cooccurrence(corpus, vocabulary, window=WINDOW):
    index = {word: position for position, word in enumerate(vocabulary)}
    matrix = [[0.0] * len(vocabulary) for _ in vocabulary]
    for sentence in corpus:
        words = sentence.split()
        for position, word in enumerate(words):
            for offset in range(1, window + 1):
                for neighbour_position in (position - offset, position + offset):
                    if 0 <= neighbour_position < len(words):
                        matrix[index[word]][index[words[neighbour_position]]] += 1
    return matrix


def ppmi(matrix):
    total = sum(sum(row) for row in matrix)
    rows = [sum(row) for row in matrix]
    columns = [sum(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix))]
    result = [[0.0] * len(matrix) for _ in matrix]
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            if matrix[i][j] > 0 and rows[i] and columns[j]:
                value = math.log2((matrix[i][j] * total) / (rows[i] * columns[j]))
                result[i][j] = max(0.0, value)
    return result


def main():
    matrix = ppmi(cooccurrence(CORPUS, VOCABULARY))
    for word, row in zip(VOCABULARY, matrix):
        print(f"{word:<9}", " ".join(f"{value:4.2f}" for value in row))
    return matrix


if __name__ == "__main__":
    main()
