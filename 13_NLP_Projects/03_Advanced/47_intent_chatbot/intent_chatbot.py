"""Advanced 47 - Intent Classification Chatbot

Classify user messages into intents and reply with templates.

Run:
    python intent_chatbot.py
"""
import math
import re
from collections import Counter, defaultdict

TRAINING = [
    ("hello there", "greet"), ("hi how are you", "greet"), ("good morning", "greet"),
    ("bye see you later", "goodbye"), ("goodbye for now", "goodbye"),
    ("what is the weather today", "weather"), ("will it rain tomorrow", "weather"),
    ("is it sunny outside", "weather"),
    ("what time is it", "time"), ("tell me the current time", "time"),
    ("who are you", "identity"), ("what is your name", "identity"),
    ("help me please", "help"), ("i need help", "help"),
]
RESPONSES = {
    "greet": "Hello! How can I help you today?",
    "goodbye": "Goodbye, have a great day!",
    "weather": "I cannot see outside, but I can help you plan around the forecast.",
    "time": "You can check the clock on your device for the exact local time.",
    "identity": "I am a tiny rule-and-Naive-Bayes chatbot built in pure Python.",
    "help": "Ask me about the weather, the time, or just say hello.",
    "unknown": "Sorry, I did not understand that. Try asking for help.",
}
MESSAGES = ["hello", "what is the weather tomorrow", "what is your name",
            "i need help", "tell me the time", "goodbye"]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def train(data):
    counts = defaultdict(Counter)
    priors = Counter()
    vocabulary = set()
    for text, intent in data:
        tokens = tokenize(text)
        counts[intent].update(tokens)
        priors[intent] += 1
        vocabulary.update(tokens)
    table = {}
    for intent in counts:
        total = sum(counts[intent].values())
        table[intent] = {
            "prior": math.log(priors[intent] / len(data)),
            "log": {word: math.log((counts[intent][word] + 1) / (total + len(vocabulary)))
                    for word in vocabulary},
        }
    return table


def classify(text, table):
    scores = {intent: info["prior"] + sum(info["log"].get(token, math.log(1e-9)) for token in tokenize(text))
              for intent, info in table.items()}
    return max(scores, key=scores.get)


def main():
    table = train(TRAINING)
    for message in MESSAGES:
        intent = classify(message, table)
        print(f"user: {message}")
        print(f"bot : {RESPONSES.get(intent, RESPONSES['unknown'])}  [intent={intent}]")
        print()
    return table


if __name__ == "__main__":
    main()
