<div align="center">

# Words With a Suffix

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 39 of 50 · Basic**

Find words that end with a chosen suffix.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../38_words_with_prefix/README.md) · [Next →](../40_contains_keyword/README.md)

</div>

---

## ✨ What it does

Suffix search highlights morphology such as -ing, -tion and -ness. It is a small step towards stemming and lemmatisation.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/39_words_with_suffix
python words_with_suffix.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Words ending with 'ing':
 - bring
 - coding
 - learning
 - planning
 - testing
Count: 5
```

## 🔍 How it works

1. Extract lowercase words.
2. Keep words ending with the suffix.
3. Print the matches and their count.

## 🧩 Key concepts

- **Suffixes**
- **Morphology**
- **Filtering**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../38_words_with_prefix/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../40_contains_keyword/README.md)

</div>
