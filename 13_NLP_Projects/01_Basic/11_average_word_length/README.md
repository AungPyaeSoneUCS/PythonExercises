<div align="center">

# Average Word Length

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 11 of 50 · Basic**

Compute the mean, shortest and longest word length.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../10_vocabulary_size/README.md) · [Next →](../12_longest_words/README.md)

</div>

---

## ✨ What it does

Average word length is a simple readability signal. Long words tend to make text harder to read, while short words keep it brisk.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/11_average_word_length
python average_word_length.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Words: 15
Average length: 7.4
Shortest: 3  Longest: 14
Longest word: sophistication
```

## 🔍 How it works

1. Tokenize words and ignore punctuation.
2. Collect each word length.
3. Report mean, minimum and maximum.

## 🧩 Key concepts

- **Mean**
- **Descriptive statistics**
- **Readability signals**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../10_vocabulary_size/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../12_longest_words/README.md)

</div>
