"""Advanced 15 - Skip-Gram Word Embeddings

Train word vectors with a NumPy skip-gram model.

Run:
    python skipgram_embeddings.py
"""
import numpy as np

CORPUS = (
    "the cat drinks milk and eats fish . "
    "the dog drinks water and eats meat . "
    "the cat and the dog are pets . "
    "a pet needs food and water . "
    "the cat chases a mouse . "
    "the dog chases the cat ."
)
WINDOW = 2
DIM = 10
EPOCHS = 400
LEARNING_RATE = 0.05


def tokenize(text):
    return text.split()


def pairs(tokens, window=WINDOW):
    result = []
    for index, centre in enumerate(tokens):
        for offset in range(1, window + 1):
            for neighbour in (index - offset, index + offset):
                if 0 <= neighbour < len(tokens):
                    result.append((centre, tokens[neighbour]))
    return result


def softmax(logits):
    shifted = logits - logits.max()
    values = np.exp(shifted)
    return values / values.sum()


def train(tokens, epochs=EPOCHS, dim=DIM, learning_rate=LEARNING_RATE, seed=4):
    vocabulary = sorted(set(tokens))
    index = {word: position for position, word in enumerate(vocabulary)}
    rng = np.random.default_rng(seed)
    centre_vectors = rng.normal(0, 0.1, (len(vocabulary), dim))
    context_vectors = rng.normal(0, 0.1, (len(vocabulary), dim))
    data = [(index[a], index[b]) for a, b in pairs(tokens)]
    losses = []
    for epoch in range(epochs):
        total_loss = 0.0
        for centre, context in data:
            logits = context_vectors @ centre_vectors[centre]
            probabilities = softmax(logits)
            total_loss -= np.log(probabilities[context] + 1e-12)
            gradient = probabilities.copy()
            gradient[context] -= 1.0
            update = gradient @ context_vectors
            context_vectors -= learning_rate * np.outer(gradient, centre_vectors[centre])
            centre_vectors[centre] -= learning_rate * update
        if epoch % 100 == 0:
            losses.append((epoch, total_loss / len(data)))
    return vocabulary, centre_vectors, losses


def cosine(a, b):
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    return float(np.dot(a, b) / denominator) if denominator else 0.0


def main():
    tokens = tokenize(CORPUS)
    vocabulary, vectors, losses = train(tokens)
    print("Vocabulary:", len(vocabulary), " Dimension:", DIM)
    for epoch, loss in losses:
        print(f"epoch {epoch:3d} loss={loss:.4f}")
    target = "cat"
    target_vector = vectors[vocabulary.index(target)]
    scores = sorted(((cosine(target_vector, vector), word)
                     for word, vector in zip(vocabulary, vectors) if word != target), reverse=True)
    print(f"Nearest neighbours of {target!r}:")
    for score, word in scores[:6]:
        print(f"  {word:<8} {score:.3f}")
    return vectors


if __name__ == "__main__":
    main()
