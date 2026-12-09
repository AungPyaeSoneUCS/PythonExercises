<div align="center">

# Remove All Whitespace

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 23 of 50 · Basic**

Delete spaces, tabs and newlines from a string.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../22_kebab_case/README.md) · [Next →](../24_collapse_spaces/README.md)

</div>

---

## ✨ What it does

Some identifiers and compact encodings cannot contain whitespace. This project removes every whitespace character and reports how many were dropped.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/23_remove_whitespace
python remove_whitespace.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Input   : '  NLP\tprojects\nare fun to build  '
Compact : 'NLPprojectsarefuntobuild'
Removed : 9 whitespace characters
```

## 🔍 How it works

1. Use a regex that matches every whitespace character.
2. Replace matches with an empty string.
3. Print the compact result and the number removed.

## 🧩 Key concepts

- **Regex substitution**
- **Whitespace classes**
- **String length**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../22_kebab_case/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../24_collapse_spaces/README.md)

</div>
