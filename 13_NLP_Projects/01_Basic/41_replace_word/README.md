<div align="center">

# Replace a Whole Word

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 41 of 50 · Basic**

Replace a word without touching longer words that contain it.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../40_contains_keyword/README.md) · [Next →](../42_remove_duplicate_words/README.md)

</div>

---

## ✨ What it does

Naive string replacement also changes substrings. Word boundaries keep the change limited to complete words and preserve letter case in the replacement.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/41_replace_word
python replace_word.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Before: This project is fun. The fun factor matters, but functioning software matters more. Fun projects teach real skills.
After : This project is exciting. The exciting factor matters, but functioning software matters more. exciting projects teach real skills.
```

## 🔍 How it works

1. Compile a case-insensitive pattern wrapped in word boundaries.
2. Substitute the replacement text.
3. Show the before and after versions.

## 🧩 Key concepts

- **Word boundaries**
- **Case-insensitive regex**
- **Substitution**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../40_contains_keyword/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../42_remove_duplicate_words/README.md)

</div>
