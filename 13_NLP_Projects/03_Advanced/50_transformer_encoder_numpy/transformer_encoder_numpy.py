"""Advanced 50 - Transformer Encoder Block

Build a mini encoder block with attention, FFN and layer norm.

Run:
    python transformer_encoder_numpy.py
"""
import numpy as np

TOKENS = ["<s>", "the", "cat", "sat", "</s>"]
DIM = 8
HEADS = 2
SEED = 3


def layer_norm(x, eps=1e-6):
    mean = x.mean(axis=-1, keepdims=True)
    variance = x.var(axis=-1, keepdims=True)
    return (x - mean) / np.sqrt(variance + eps)


def softmax(x):
    shifted = x - x.max(axis=-1, keepdims=True)
    values = np.exp(shifted)
    return values / values.sum(axis=-1, keepdims=True)


def split_heads(x, heads):
    batch, length, dim = x.shape
    return x.reshape(batch, length, heads, dim // heads).transpose(0, 2, 1, 3)


def merge_heads(x, dim):
    batch, heads, length, head_dim = x.shape
    return x.transpose(0, 2, 1, 3).reshape(batch, length, heads * head_dim)


class MultiHeadAttention:
    def __init__(self, dim, heads, seed=0):
        rng = np.random.default_rng(seed)
        self.heads = heads
        self.wq = rng.normal(0, 0.3, (dim, dim))
        self.wk = rng.normal(0, 0.3, (dim, dim))
        self.wv = rng.normal(0, 0.3, (dim, dim))
        self.wo = rng.normal(0, 0.3, (dim, dim))

    def __call__(self, x):
        queries = split_heads(x @ self.wq, self.heads)
        keys = split_heads(x @ self.wk, self.heads)
        values = split_heads(x @ self.wv, self.heads)
        scores = queries @ keys.transpose(0, 1, 3, 2) / np.sqrt(queries.shape[-1])
        weights = softmax(scores)
        context = weights @ values
        return merge_heads(context, x.shape[-1]) @ self.wo, weights


def feed_forward(x):
    hidden = np.maximum(0, x @ np.ones((x.shape[-1], 2 * x.shape[-1])) * 0.1)
    return hidden @ np.ones((2 * x.shape[-1], x.shape[-1])) * 0.1


def encoder_block(x, attention):
    attended, weights = attention(x)
    x = layer_norm(x + attended)
    x = layer_norm(x + feed_forward(x))
    return x, weights


def main():
    rng = np.random.default_rng(SEED)
    embeddings = rng.normal(0, 0.4, (1, len(TOKENS), DIM))
    attention = MultiHeadAttention(DIM, HEADS, SEED)
    output, weights = encoder_block(embeddings, attention)
    print("Tokens:", TOKENS)
    print("Input shape:", embeddings.shape)
    print("Output shape:", output.shape)
    print("Attention shape:", weights.shape)
    print("\nFirst head attention weights:")
    print(np.round(weights[0, 0], 3))
    print("\nOutput first token:", np.round(output[0, 0], 3))
    print("Output norm per token:", np.round(np.linalg.norm(output[0], axis=1), 3))
    return output


if __name__ == "__main__":
    main()
