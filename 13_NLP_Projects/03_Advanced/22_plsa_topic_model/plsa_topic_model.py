"""Advanced 22 - PLSA Topic Model

Estimate topics with expectation maximisation.

Run:
    python plsa_topic_model.py
"""
import math

DOCUMENTS = [
    "cat dog pet food".split(),
    "dog cat pet animal".split(),
    "stock market price shares".split(),
    "market trading shares price".split(),
    "football team goal match".split(),
    "team match goal player".split(),
]
TOPICS = 3
ITERATIONS = 60


def main():
    vocabulary = sorted({word for document in DOCUMENTS for word in document})
    index = {word: position for position, word in enumerate(vocabulary)}
    size = len(vocabulary)
    docs = [[index[word] for word in document] for document in DOCUMENTS]
    topic_prior = [1 / TOPICS] * TOPICS
    doc_topic = [[1 / TOPICS] * TOPICS for _ in DOCUMENTS]
    word_topic = [[1 / size] * size for _ in range(TOPICS)]
    history = []
    for iteration in range(ITERATIONS):
        responsibilities = []
        log_likelihood = 0.0
        for d, document in enumerate(docs):
            per_document = []
            for word in document:
                scores = [topic_prior[z] * doc_topic[d][z] * word_topic[z][word] for z in range(TOPICS)]
                total = sum(scores) or 1e-12
                log_likelihood += math.log(total)
                per_document.append([score / total for score in scores])
            responsibilities.append(per_document)
        doc_topic = [[0.0] * TOPICS for _ in DOCUMENTS]
        word_topic = [[1e-9] * size for _ in range(TOPICS)]
        topic_prior = [0.0] * TOPICS
        for d, document in enumerate(docs):
            for position, word in enumerate(document):
                for z in range(TOPICS):
                    value = responsibilities[d][position][z]
                    doc_topic[d][z] += value
                    word_topic[z][word] += value
                    topic_prior[z] += value
        for d in range(len(docs)):
            total = sum(doc_topic[d]) or 1e-12
            doc_topic[d] = [value / total for value in doc_topic[d]]
        for z in range(TOPICS):
            total = sum(word_topic[z]) or 1e-12
            word_topic[z] = [value / total for value in word_topic[z]]
        grand = sum(topic_prior) or 1e-12
        topic_prior = [value / grand for value in topic_prior]
        history.append(log_likelihood)
    for z in range(TOPICS):
        ranked = sorted(range(size), key=lambda i: word_topic[z][i], reverse=True)[:5]
        print(f"Topic {z + 1}: " + ", ".join(f"{vocabulary[i]}({word_topic[z][i]:.2f})" for i in ranked))
    print("Log-likelihood first/last:", round(history[0], 2), round(history[-1], 2))
    print("Topic prior:", [round(value, 3) for value in topic_prior])
    return word_topic


if __name__ == "__main__":
    main()
