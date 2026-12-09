<div align="center">

# Remove Punctuation

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 04 of 50 · Basic**

Strip punctuation characters while keeping the words readable.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../03_lowercase_normalize/README.md) · [Next →](../05_remove_stopwords/README.md)

</div>

---

## ✨ What it does

Punctuation is useful for sentence boundaries but often removed before word counting. This project uses str.translate for a fast character-level filter.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/04_remove_punctuation
python remove_punctuation.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Original : Hello, world! NLP isn't hard... it's fun; really?
Cleaned  : Hello world NLP isnt hard its fun really
Removed  : 9 characters
```

## 🔍 How it works

1. Build a translation table from the punctuation set.
2. Translate the sample text.
3. Compare the original and cleaned strings.

## 🧩 Key concepts

- **string.punctuation**
- **str.translate**
- **Character filtering**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../03_lowercase_normalize/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../05_remove_stopwords/README.md)

</div>
