"""Advanced 36 - Composable NLP Pipeline

Chain text processing steps behind one fit-transform interface.

Run:
    python nlp_pipeline_class.py
"""
import re


class Lowercase:
    def transform(self, text):
        return text.lower()


class Tokenize:
    def __init__(self, pattern=r"[a-z']+"):
        self.pattern = pattern

    def transform(self, text):
        return re.findall(self.pattern, text if isinstance(text, str) else " ".join(text))


class RemoveStopwords:
    def __init__(self, stopwords=None):
        self.stopwords = set(stopwords or {"the", "a", "an", "and", "is", "are", "was",
                                           "were", "of", "to", "in", "on", "over", "it"})

    def transform(self, tokens):
        return [token for token in tokens if token not in self.stopwords]


class Stem:
    def __init__(self, suffixes=("ing", "ed", "ly", "es", "s")):
        self.suffixes = suffixes

    def transform(self, tokens):
        result = []
        for token in tokens:
            for suffix in self.suffixes:
                if token.endswith(suffix) and len(token) - len(suffix) >= 3:
                    token = token[:-len(suffix)]
                    break
            result.append(token)
        return result


class Pipeline:
    def __init__(self, steps):
        self.steps = steps

    def run(self, text, trace=False):
        value = text
        for step in self.steps:
            value = step.transform(value)
            if trace:
                print(f"  {step.__class__.__name__:<16} -> {value}")
        return value


def main():
    text = "The quick brown foxes were JUMPING over the lazy dogs, and they kept running!"
    pipeline = Pipeline([Lowercase(), Tokenize(), RemoveStopwords(), Stem()])
    print("Input:", text)
    print("Trace:")
    result = pipeline.run(text, trace=True)
    print("Result:", result)
    print("Tokens:", len(result))
    return result


if __name__ == "__main__":
    main()
