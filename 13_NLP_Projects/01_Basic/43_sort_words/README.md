<div align="center">

# Sort Words Alphabetically

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 43 of 50 · Basic**

Deduplicate a word list and sort it case-insensitively.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../42_remove_duplicate_words/README.md) · [Next →](../44_sort_words_by_length/README.md)

</div>

---

## ✨ What it does

Alphabetical vocabularies are easier to scan and compare. Sorting with a casefold key gives a consistent order on every platform.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/43_sort_words
python sort_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Sorted vocabulary:
apple, Banana, banana, Cherry, date, elderberry
Fig, grape, kiwi, lemon, mango
Count: 11
```

## 🔍 How it works

1. Tokenize the text and lowercase the words.
2. Build a set to remove duplicates.
3. Sort with a case-insensitive key.

## 🧩 Key concepts

- **Sorting keys**
- **casefold**
- **Vocabulary**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../42_remove_duplicate_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../44_sort_words_by_length/README.md)

</div>
