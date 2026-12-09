<div align="center">

# Words Starting With a Letter

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 36 of 50 · Basic**

Filter a vocabulary to words that begin with a chosen letter.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../35_letter_frequency/README.md) · [Next →](../37_ends_with_letter/README.md)

</div>

---

## ✨ What it does

Prefix filtering is a building block for dictionaries, autocomplete and word games.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/36_starts_with_letter
python starts_with_letter.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Words starting with 'p':
patterns, playful, poets, powers, practical, practise, precise, prefer, programmers, projects, prose, punctuation, python
Count: 13
```

## 🔍 How it works

1. Tokenize and deduplicate the words.
2. Keep words whose first letter matches the target.
3. Sort and print the matches.

## 🧩 Key concepts

- **startswith**
- **Filtering**
- **Vocabulary**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../35_letter_frequency/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../37_ends_with_letter/README.md)

</div>
