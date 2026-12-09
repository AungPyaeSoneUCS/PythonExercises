"""Advanced 16 - GloVe-Style Embeddings

Build dense vectors from weighted log co-occurrence counts.

Run:
    python glove_style_embeddings.py
"""
import numpy as np

CORPUS = [
    "the cat drinks milk", "the dog drinks water", "the cat eats fish",
    "the dog eats meat", "the mouse eats cheese", "the cat chases the mouse",
    "the dog chases the cat", "the mouse likes cheese", "a pet needs food",
    "a pet needs water", "the cat likes milk", "the dog likes water",
]
WINDOW = 2
DIM = 12


def tokenize(corpus):
    return [sentence.split() for sentence in corpus]


def cooccurrence(sentences, window=WINDOW):
    vocabulary = sorted({word for sentence in sentences for word in sentence})
    index = {word: position for position, word in enumerate(vocabulary)}
    counts = np.zeros((len(vocabulary), len(vocabulary)))
    for sentence in sentences:
        for position, word in enumerate(sentence):
            for offset in range(1, window + 1):
                for neighbour in (position - offset, position + offset):
                    if 0 <= neighbour < len(sentence):
                        counts[index[word], index[sentence[neighbour]]] += 1
    return vocabulary, counts


def main():
    sentences = tokenize(CORPUS)
    vocabulary, counts = cooccurrence(sentences)
    weighted = np.log1p(counts)
    totals = counts.sum(axis=1, keepdims=True)
    weights = np.minimum(1.0, (counts / (totals + 1e-9)) * 10)
    matrix = weighted * weights
    u, s, _ = np.linalg.svd(matrix, full_matrices=False)
    vectors = u[:, :DIM] * np.sqrt(s[:DIM])
    print("Vocabulary:", len(vocabulary), " Matrix shape:", matrix.shape)
    print("Top singular values:", np.round(s[:5], 2))
    target = vocabulary.index("cat")
    norms = np.linalg.norm(vectors, axis=1) * np.linalg.norm(vectors[target])
    scores = [(float(np.dot(vectors[target], vectors[i]) / norms[i]), vocabulary[i])
              for i in range(len(vocabulary)) if i != target]
    print("Nearest to cat:")
    for score, word in sorted(scores, reverse=True)[:6]:
        print(f"  {word:<8} {score:.3f}")
    return vectors


if __name__ == "__main__":
    main()
