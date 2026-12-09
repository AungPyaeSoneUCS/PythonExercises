<div align="center">

# Words Ending With a Letter

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 37 of 50 · Basic**

Find vocabulary items that end with a target letter.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../36_starts_with_letter/README.md) · [Next →](../38_words_with_prefix/README.md)

</div>

---

## ✨ What it does

Suffix filters help with rhyme lists, morphology exercises and pattern-based search.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/37_ends_with_letter
python ends_with_letter.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Words ending with 'g':
coding, glowing, growing, learning, practising, reading, rewarding, understanding, writing
Count: 9
```

## 🔍 How it works

1. Tokenize and deduplicate the words.
2. Keep words whose final letter matches the target.
3. Print the sorted result.

## 🧩 Key concepts

- **endswith**
- **Filtering**
- **Morphology**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../36_starts_with_letter/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../38_words_with_prefix/README.md)

</div>
