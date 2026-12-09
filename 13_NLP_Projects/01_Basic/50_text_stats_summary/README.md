<div align="center">

# Text Statistics Summary

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 50 of 50 · Basic**

Report characters, words, sentences, vocabulary and averages.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../49_caesar_cipher/README.md) · [End of level →](../README.md)

</div>

---

## ✨ What it does

A compact statistics panel is a useful first look at any text. It combines several earlier projects into one clear report.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/50_text_stats_summary
python text_stats_summary.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Text statistics
  characters      199
  letters         169
  words           27
  unique_words    25
  sentences       3
  avg_word_length 6.26
```

## 🔍 How it works

1. Count characters and alphabetic characters.
2. Tokenize words and split sentences.
3. Compute vocabulary size and average word length.

## 🧩 Key concepts

- **Text metrics**
- **Aggregation**
- **Reporting**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../49_caesar_cipher/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [End of level →](../README.md)

</div>
