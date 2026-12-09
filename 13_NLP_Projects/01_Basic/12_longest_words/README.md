<div align="center">

# Longest Words

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 12 of 50 · Basic**

Find the longest distinct words in a document.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../11_average_word_length/README.md) · [Next →](../13_shortest_words/README.md)

</div>

---

## ✨ What it does

Longest-word lists are useful for vocabulary exercises, readability checks and spotting technical jargon.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/12_longest_words
python longest_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
14  regularization
13  lemmatization
13  Understanding
12  tokenization
10  processing
 8  evaluate
```

## 🔍 How it works

1. Extract words and remove duplicates.
2. Sort by length descending, then alphabetically.
3. Print the top six with their lengths.

## 🧩 Key concepts

- **Sorting with keys**
- **Set deduplication**
- **Length ranking**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../11_average_word_length/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../13_shortest_words/README.md)

</div>
