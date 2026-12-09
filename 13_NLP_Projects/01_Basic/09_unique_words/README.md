<div align="center">

# Unique Words

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 09 of 50 · Basic**

List every distinct word in alphabetical order.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../08_top_words/README.md) · [Next →](../10_vocabulary_size/README.md)

</div>

---

## ✨ What it does

The set of distinct words is the vocabulary. Sorting it makes duplicates obvious and gives a stable view of the text.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/09_unique_words
python unique_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Unique words: 19
a, also, and, better, easier, good, grows, ideas
improves, makes, read, reading, share, to, vocabulary, when
widely, writing, you
```

## 🔍 How it works

1. Tokenize and lowercase the sample text.
2. Build a set to remove duplicates.
3. Sort the set and print it.

## 🧩 Key concepts

- **Sets**
- **Vocabulary**
- **Sorting**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../08_top_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../10_vocabulary_size/README.md)

</div>
