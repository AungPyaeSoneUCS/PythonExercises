<div align="center">

# One-Hot Encode Tokens

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 22 of 50 · Normal**

Turn each word into a vector with a single active position.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../21_binary_bag_of_words/README.md) · [Next →](../23_cooccurrence_matrix/README.md)

</div>

---

## ✨ What it does

One-hot vectors give every token a unique identity. They are sparse and ignore meaning, but they are the starting point for many neural text models.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/22_one_hot_encoding
python one_hot_encoding.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary: {'encode': 0, 'token': 1, 'vectors': 2, 'words': 3}
token    [0, 1, 0, 0]
vectors  [0, 0, 1, 0]
encode   [1, 0, 0, 0]
words    [0, 0, 0, 1]
```

## 🔍 How it works

1. Assign every vocabulary word an integer index.
2. Create a zero vector as long as the vocabulary.
3. Set the index of the word to one.

## 🧩 Key concepts

- **One-hot vectors**
- **Vocabulary indices**
- **Sparse representation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../21_binary_bag_of_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../23_cooccurrence_matrix/README.md)

</div>
