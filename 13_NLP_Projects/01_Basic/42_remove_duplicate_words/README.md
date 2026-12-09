<div align="center">

# Remove Duplicate Words

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 42 of 50 · Basic**

Keep the first occurrence of each word and drop repeats.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../41_replace_word/README.md) · [Next →](../43_sort_words/README.md)

</div>

---

## ✨ What it does

Repeated words are common in drafts and speech transcripts. Removing duplicates while preserving order is a useful cleanup step.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/42_remove_duplicate_words
python remove_duplicate_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Before: the quick brown fox jumps over the lazy dog the fox jumps again over the dog and the fox keeps jumping
After : the quick brown fox jumps over lazy dog again and keeps jumping
Words removed: 9
```

## 🔍 How it works

1. Split the text into words.
2. Track words already seen using a case-insensitive set.
3. Append only new words and join the result.

## 🧩 Key concepts

- **Order preservation**
- **Sets**
- **Deduplication**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../41_replace_word/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../43_sort_words/README.md)

</div>
