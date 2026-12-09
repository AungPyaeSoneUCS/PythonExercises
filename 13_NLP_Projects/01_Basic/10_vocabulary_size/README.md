<div align="center">

# Vocabulary Size and Diversity

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 10 of 50 · Basic**

Measure vocabulary size and the type-token ratio.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../09_unique_words/README.md) · [Next →](../11_average_word_length/README.md)

</div>

---

## ✨ What it does

Vocabulary size counts distinct words; the type-token ratio divides that by the total token count. Together they describe lexical diversity.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/10_vocabulary_size
python vocabulary_size.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Tokens: 26
Types (unique words): 18
Type-token ratio: 0.692
Interpretation: diverse
```

## 🔍 How it works

1. Tokenize the text into words.
2. Count total tokens and distinct types.
3. Divide types by tokens and print the ratio.

## 🧩 Key concepts

- **Tokens versus types**
- **Type-token ratio**
- **Lexical diversity**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../09_unique_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../11_average_word_length/README.md)

</div>
