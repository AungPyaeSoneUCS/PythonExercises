<div align="center">

# Bag of Words

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 20 of 50 · Normal**

Represent a document as term counts in a fixed vocabulary.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../19_stopword_filter_custom/README.md) · [Next →](../21_binary_bag_of_words/README.md)

</div>

---

## ✨ What it does

A bag of words ignores order but keeps counts. It is the simplest vector representation for text classification and retrieval.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/20_bag_of_words
python bag_of_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary: ['and', 'barked', 'cat', 'dog', 'played', 'slept', 'the', 'while']
Vector    : [2, 1, 2, 2, 1, 1, 4, 1]
Length    : 8
```

## 🔍 How it works

1. Build a sorted vocabulary from the document.
2. Count each vocabulary term.
3. Print the vocabulary and the count vector.

## 🧩 Key concepts

- **Vectorisation**
- **Term counts**
- **Vocabulary**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../19_stopword_filter_custom/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../21_binary_bag_of_words/README.md)

</div>
