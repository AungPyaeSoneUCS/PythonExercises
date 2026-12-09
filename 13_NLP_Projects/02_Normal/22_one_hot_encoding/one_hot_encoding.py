"""Normal 22 - One-Hot Encode Tokens

Turn each word into a vector with a single active position.

Run:
    python one_hot_encoding.py
"""
TEXT = "token vectors encode words"
words = TEXT.split()
vocabulary = {word: index for index, word in enumerate(sorted(set(words)))}


def one_hot(word):
    vector = [0] * len(vocabulary)
    vector[vocabulary[word]] = 1
    return vector


def main():
    print("Vocabulary:", vocabulary)
    for word in words:
        print(f"{word:<8} {one_hot(word)}")
    return [one_hot(word) for word in words]


if __name__ == "__main__":
    main()
