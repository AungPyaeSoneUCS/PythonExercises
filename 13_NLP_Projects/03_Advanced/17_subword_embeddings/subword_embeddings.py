"""Advanced 17 - Subword Character Embeddings

Represent words by hashing their character n-grams.

Run:
    python subword_embeddings.py
"""
import hashlib
import math

WORDS = ["cat", "cats", "catty", "dog", "dogs", "running", "runner", "runs",
         "language", "languages", "linguistics", "python", "pythons"]
DIM = 32
N = 3


def ngrams(word):
    padded = f"<{word}>"
    return [padded[index:index + N] for index in range(len(padded) - N + 1)]


def embed(word):
    vector = [0.0] * DIM
    for gram in ngrams(word):
        digest = hashlib.md5(gram.encode("utf-8")).hexdigest()
        bucket = int(digest[:8], 16) % DIM
        sign = 1.0 if int(digest[8:10], 16) % 2 == 0 else -1.0
        vector[bucket] += sign
    norm = math.sqrt(sum(value * value for value in vector)) or 1.0
    return [value / norm for value in vector]


def cosine(a, b):
    return sum(x * y for x, y in zip(a, b))


def main():
    vectors = {word: embed(word) for word in WORDS}
    print("Dimensions:", DIM, " N-gram size:", N)
    print("Example n-grams for 'cat':", ngrams("cat"))
    for word in ["cat", "dog", "running", "language"]:
        scored = sorted(((cosine(vectors[word], vectors[other]), other)
                         for other in WORDS if other != word), reverse=True)
        print(f"\nClosest to {word!r}:")
        for score, other in scored[:4]:
            print(f"  {other:<12} {score:.3f}")
    return vectors


if __name__ == "__main__":
    main()
