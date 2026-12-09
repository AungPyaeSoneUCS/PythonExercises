<div align="center">

# Word Frequency

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 07 of 50 · Basic**

Count how often each word appears, ignoring case.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../06_char_frequency/README.md) · [Next →](../08_top_words/README.md)

</div>

---

## ✨ What it does

Word frequency is the backbone of keyword extraction, search ranking and vocabulary analysis.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/07_word_frequency
python word_frequency.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary size: 13
the        7
cat        2
sat        2
on         2
mat        2
dog        2
and        2
became     2
log        1
friends    1
their      1
favourite  1
place      1
```

## 🔍 How it works

1. Extract lowercase word tokens.
2. Count them with Counter.
3. Print the ranked frequency table.

## 🧩 Key concepts

- **Tokenisation**
- **Counter**
- **Case folding**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../06_char_frequency/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../08_top_words/README.md)

</div>
