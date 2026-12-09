"""Advanced 20 - LDA Topic Model

Discover latent topics with collapsed Gibbs sampling.

Run:
    python lda_topic_model.py
"""
import random
import re
from collections import Counter

DOCUMENTS = [
    "cat dog pet food water milk fish meat",
    "dog cat pet animal food water",
    "stock market price trading shares profit",
    "market trading shares price profit stock",
    "football team goal match player score",
    "team match goal player football score",
    "cat milk fish pet food",
    "stock shares profit trading market",
]
TOPICS = 3
ALPHA, BETA = 0.1, 0.01
ITERATIONS = 400
SEED = 11


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def main():
    rng = random.Random(SEED)
    tokenized = [tokenize(document) for document in DOCUMENTS]
    vocabulary = sorted({word for document in tokenized for word in document})
    word_index = {word: position for position, word in enumerate(vocabulary)}
    documents = [[word_index[word] for word in document] for document in tokenized]
    document_topics = [[rng.randrange(TOPICS) for _ in document] for document in documents]
    doc_topic = [[0] * TOPICS for _ in documents]
    topic_word = [[0] * len(vocabulary) for _ in range(TOPICS)]
    topic_total = [0] * TOPICS
    for index, document in enumerate(documents):
        for position, word in enumerate(document):
            topic = document_topics[index][position]
            doc_topic[index][topic] += 1
            topic_word[topic][word] += 1
            topic_total[topic] += 1
    for _ in range(ITERATIONS):
        for index, document in enumerate(documents):
            for position, word in enumerate(document):
                old = document_topics[index][position]
                doc_topic[index][old] -= 1
                topic_word[old][word] -= 1
                topic_total[old] -= 1
                weights = []
                for topic in range(TOPICS):
                    weight = ((doc_topic[index][topic] + ALPHA)
                              * (topic_word[topic][word] + BETA)
                              / (topic_total[topic] + BETA * len(vocabulary)))
                    weights.append(weight)
                total = sum(weights)
                pick = rng.random() * total
                running = 0.0
                chosen = TOPICS - 1
                for topic, weight in enumerate(weights):
                    running += weight
                    if running >= pick:
                        chosen = topic
                        break
                document_topics[index][position] = chosen
                doc_topic[index][chosen] += 1
                topic_word[chosen][word] += 1
                topic_total[chosen] += 1
    for topic in range(TOPICS):
        ranked = sorted(((topic_word[topic][index], word) for index, word in enumerate(vocabulary)), reverse=True)
        print(f"Topic {topic + 1}: " + ", ".join(word for _, word in ranked[:6]))
    print("Document mixtures:")
    for index, row in enumerate(doc_topic, 1):
        total = sum(row) or 1
        print(f"  doc {index}: " + ", ".join(f"T{t + 1}={count / total:.2f}" for t, count in enumerate(row)))
    return doc_topic


if __name__ == "__main__":
    main()
