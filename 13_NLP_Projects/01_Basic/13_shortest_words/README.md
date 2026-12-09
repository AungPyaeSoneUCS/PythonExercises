<div align="center">

# Shortest Content Words

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 13 of 50 · Basic**

List short words while skipping one- and two-letter noise.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../12_longest_words/README.md) · [Next →](../14_count_vowels_consonants/README.md)

</div>

---

## ✨ What it does

Very short tokens are often articles, prepositions or leftovers. Filtering them shows the compact content words that remain.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/13_shortest_words
python shortest_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Short content words:
and, big, but, can, fun, set, the, use, each, tool, build, ideas, small, tools
Count: 14
```

## 🔍 How it works

1. Tokenize and lowercase the text.
2. Keep words of length three to five.
3. Sort by length and then alphabetically.

## 🧩 Key concepts

- **Length filters**
- **Sorting**
- **Content words**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../12_longest_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../14_count_vowels_consonants/README.md)

</div>
