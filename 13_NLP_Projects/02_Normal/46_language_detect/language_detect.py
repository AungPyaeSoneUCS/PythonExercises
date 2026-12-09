"""Normal 46 - Detect Language with Stopwords

Identify English, Spanish, French or German from function words.

Run:
    python language_detect.py
"""
import re

SAMPLES = {
    "english": "the quick brown fox jumps over the lazy dog and runs into the forest",
    "spanish": "el rápido zorro marrón salta sobre el perro perezoso y corre por el bosque",
    "french": "le renard brun rapide saute par-dessus le chien paresseux et court dans la forêt",
    "german": "der schnelle braune fuchs springt über den faulen hund und läuft in den wald",
}
PROFILES = {
    "english": {"the", "and", "over", "into", "is", "of", "to", "a"},
    "spanish": {"el", "la", "los", "las", "y", "sobre", "por", "del", "un", "una"},
    "french": {"le", "la", "les", "et", "sur", "par", "du", "un", "une", "dans"},
    "german": {"der", "die", "das", "und", "über", "den", "ein", "eine", "im", "in"},
}


def detect(text):
    words = set(re.findall(r"[a-zà-ÿ]+", text.lower()))
    scores = {}
    for language, profile in PROFILES.items():
        scores[language] = len(words & profile) / len(profile)
    return max(scores, key=scores.get), scores


def main():
    for expected, text in SAMPLES.items():
        language, scores = detect(text)
        formatted = ", ".join(f"{name}={score:.2f}" for name, score in sorted(scores.items()))
        print(f"{expected:<9} -> {language:<9} ({formatted})")
    return detect(SAMPLES["english"])[0]


if __name__ == "__main__":
    main()
