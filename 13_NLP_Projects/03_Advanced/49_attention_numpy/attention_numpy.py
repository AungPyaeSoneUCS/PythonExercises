"""Advanced 49 - Scaled Dot-Product Attention

Implement attention with NumPy and inspect the weight matrix.

Run:
    python attention_numpy.py
"""
import numpy as np

TOKENS = ["the", "cat", "sat", "on", "mat"]
DIM = 4
SEED = 2


def softmax(matrix):
    shifted = matrix - matrix.max(axis=-1, keepdims=True)
    values = np.exp(shifted)
    return values / values.sum(axis=-1, keepdims=True)


def attention(queries, keys, values):
    scores = queries @ keys.T / np.sqrt(queries.shape[-1])
    weights = softmax(scores)
    context = weights @ values
    return weights, context


def main():
    rng = np.random.default_rng(SEED)
    embeddings = rng.normal(0, 0.5, (len(TOKENS), DIM))
    wq = rng.normal(0, 0.5, (DIM, DIM))
    wk = rng.normal(0, 0.5, (DIM, DIM))
    wv = rng.normal(0, 0.5, (DIM, DIM))
    queries = embeddings @ wq
    keys = embeddings @ wk
    values = embeddings @ wv
    weights, context = attention(queries, keys, values)
    print("Tokens:", TOKENS)
    print("\nAttention weights:")
    print("        " + " ".join(f"{token:>6}" for token in TOKENS))
    for token, row in zip(TOKENS, weights):
        print(f"{token:<7} " + " ".join(f"{value:6.3f}" for value in row))
    print("\nRow sums:", np.round(weights.sum(axis=1), 3))
    print("Context shape:", context.shape)
    print("First context vector:", np.round(context[0], 3))
    return weights, context


if __name__ == "__main__":
    main()
