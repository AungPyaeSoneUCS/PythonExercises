<div align="center">

# Find a Keyword

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 40 of 50 · Basic**

Check whether a keyword occurs and report its word positions.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../39_words_with_suffix/README.md) · [Next →](../41_replace_word/README.md)

</div>

---

## ✨ What it does

Keyword lookup is the simplest search engine. Returning positions instead of a bare boolean makes the result easier to inspect.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/40_contains_keyword
python contains_keyword.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Keyword: 'language'
Found: True
Word positions: [1, 6, 8, 13]
Occurrences: 4
```

## 🔍 How it works

1. Tokenize the text into lowercase words.
2. Record the index of every matching word.
3. Print whether the keyword was found and where.

## 🧩 Key concepts

- **Search**
- **Enumerate**
- **Token positions**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../39_words_with_suffix/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../41_replace_word/README.md)

</div>
