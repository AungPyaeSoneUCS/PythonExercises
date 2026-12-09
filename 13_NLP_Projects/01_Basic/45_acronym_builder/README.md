<div align="center">

# Build an Acronym

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 45 of 50 · Basic**

Create an acronym from the important words in a phrase.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../44_sort_words_by_length/README.md) · [Next →](../46_initials/README.md)

</div>

---

## ✨ What it does

Acronyms take the first letter of meaningful words and skip short function words. The same idea appears in summarisation and title generation.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/45_acronym_builder
python acronym_builder.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Phrase : Natural Language Processing with Python
Acronym: NLPP
```

## 🔍 How it works

1. Split the phrase into words.
2. Skip stopwords and very short tokens.
3. Uppercase and join the first letters.

## 🧩 Key concepts

- **Initialisms**
- **Stopword filtering**
- **String joining**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../44_sort_words_by_length/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../46_initials/README.md)

</div>
