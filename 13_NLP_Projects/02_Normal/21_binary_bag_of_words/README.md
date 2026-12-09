<div align="center">

# Binary Bag of Words

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 21 of 50 · Normal**

Mark which vocabulary terms appear instead of how often.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../20_bag_of_words/README.md) · [Next →](../22_one_hot_encoding/README.md)

</div>

---

## ✨ What it does

Binary bag of words is useful when repetition matters less than presence. It is common in document classification and keyword matching.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/21_binary_bag_of_words
python binary_bag_of_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary: ['and', 'data', 'language', 'models', 'natural', 'processing', 'uses']
Binary    : [1, 1, 1, 1, 1, 1, 1]
Active terms: 7 of 7
```

## 🔍 How it works

1. Build the sorted vocabulary.
2. Check membership of each term.
3. Print a vector of ones and zeros.

## 🧩 Key concepts

- **Binary features**
- **Set membership**
- **Vectorisation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../20_bag_of_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../22_one_hot_encoding/README.md)

</div>
