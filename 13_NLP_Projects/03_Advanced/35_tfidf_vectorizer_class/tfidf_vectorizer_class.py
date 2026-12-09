"""Advanced 35 - TF-IDF Vectorizer Class

Build a reusable fit-transform vectorizer from scratch.

Run:
    python tfidf_vectorizer_class.py
"""
import math
import re
from collections import Counter

DOCUMENTS = [
    "the cat sat on the mat",
    "the dog played in the park",
    "the cat and the dog became friends",
    "a cat likes a warm mat",
]


class TfidfVectorizer:
    def __init__(self, lowercase=True, smooth_idf=True):
        self.lowercase = lowercase
        self.smooth_idf = smooth_idf
        self.vocabulary_ = {}
        self.idf_ = []

    def _tokenize(self, text):
        if self.lowercase:
            text = text.lower()
        return re.findall(r"[a-z']+", text)

    def fit(self, documents):
        tokens = [self._tokenize(document) for document in documents]
        vocabulary = sorted({token for document in tokens for token in document})
        self.vocabulary_ = {term: index for index, term in enumerate(vocabulary)}
        document_frequency = [0] * len(vocabulary)
        for document in tokens:
            for term in set(document):
                document_frequency[self.vocabulary_[term]] += 1
        total = len(documents)
        if self.smooth_idf:
            self.idf_ = [math.log((1 + total) / (1 + count)) + 1 for count in document_frequency]
        else:
            self.idf_ = [math.log(total / (count or 1)) + 1 for count in document_frequency]
        return self

    def transform(self, documents):
        rows = []
        for document in documents:
            tokens = self._tokenize(document)
            counts = Counter(tokens)
            length = len(tokens) or 1
            row = [0.0] * len(self.vocabulary_)
            for term, count in counts.items():
                if term in self.vocabulary_:
                    index = self.vocabulary_[term]
                    row[index] = (count / length) * self.idf_[index]
            rows.append(row)
        return rows

    def fit_transform(self, documents):
        return self.fit(documents).transform(documents)


def main():
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(DOCUMENTS)
    terms = list(vectorizer.vocabulary_)
    print("Vocabulary:", terms)
    print("IDF:", [round(value, 3) for value in vectorizer.idf_])
    for index, row in enumerate(matrix, 1):
        best = max(range(len(row)), key=lambda position: row[position])
        print(f"Document {index}: top term={terms[best]!r} weight={row[best]:.3f}")
        print("  " + " ".join(f"{value:4.2f}" for value in row))
    transformed = vectorizer.transform(["a warm cat"])
    print("Transform new text:", [round(value, 3) for value in transformed[0]])
    return matrix


if __name__ == "__main__":
    main()
