"""Advanced 48 - Phrase-Based Dictionary Translator

Translate short English phrases with greedy longest matching.

Run:
    python phrase_translator.py
"""
PHRASES = {
    "good morning": "buenos días",
    "good night": "buenas noches",
    "thank you": "gracias",
    "see you later": "hasta luego",
    "how are you": "cómo estás",
    "natural language processing": "procesamiento de lenguaje natural",
    "machine learning": "aprendizaje automático",
    "the cat": "el gato",
    "the dog": "el perro",
    "drinks milk": "bebe leche",
    "eats fish": "come pescado",
    "the": "el",
    "cat": "gato",
    "dog": "perro",
    "drinks": "bebe",
    "milk": "leche",
    "eats": "come",
    "fish": "pescado",
    "and": "y",
    "good": "bueno",
}
SENTENCES = [
    "the cat drinks milk",
    "the dog eats fish",
    "good morning and thank you",
    "natural language processing and machine learning",
]
MAX_PHRASE = max(len(phrase.split()) for phrase in PHRASES)


def translate(sentence):
    words = sentence.lower().split()
    output = []
    index = 0
    while index < len(words):
        matched = False
        for size in range(min(MAX_PHRASE, len(words) - index), 0, -1):
            phrase = " ".join(words[index:index + size])
            if phrase in PHRASES:
                output.append(PHRASES[phrase])
                index += size
                matched = True
                break
        if not matched:
            output.append(words[index])
            index += 1
    return " ".join(output)


def main():
    print("Dictionary entries:", len(PHRASES))
    for sentence in SENTENCES:
        print(f"EN: {sentence}")
        print(f"ES: {translate(sentence)}")
        print()
    return translate


if __name__ == "__main__":
    main()
