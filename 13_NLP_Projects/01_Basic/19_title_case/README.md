<div align="center">

# Title Case Headlines

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 19 of 50 · Basic**

Turn a sentence into headline-style title case.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../18_capitalize_sentences/README.md) · [Next →](../20_snake_case/README.md)

</div>

---

## ✨ What it does

Titles usually capitalise important words while leaving small joining words lowercase. This project uses a small stop list to decide.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/19_title_case
python title_case.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Input : the rise of natural language processing in modern software
Title : The Rise of Natural Language Processing in Modern Software
```

## 🔍 How it works

1. Split the headline into words.
2. Keep short articles, conjunctions and prepositions lowercase unless first or last.
3. Capitalise every other word.

## 🧩 Key concepts

- **Title case**
- **Context-sensitive rules**
- **String methods**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../18_capitalize_sentences/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../20_snake_case/README.md)

</div>
