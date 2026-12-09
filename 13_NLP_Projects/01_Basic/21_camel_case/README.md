<div align="center">

# Convert to camelCase

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 21 of 50 · Basic**

Build a lower camelCase identifier from a phrase.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../20_snake_case/README.md) · [Next →](../22_kebab_case/README.md)

</div>

---

## ✨ What it does

camelCase packs a multi-word name into one identifier. The first word stays lowercase and every following word is capitalised.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/21_camel_case
python camel_case.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Input: natural language processing helper
camel: naturalLanguageProcessingHelper
```

## 🔍 How it works

1. Split the phrase into lowercase words.
2. Capitalise every word except the first.
3. Join the pieces without spaces.

## 🧩 Key concepts

- **String capitalisation**
- **Identifier style**
- **Joining**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../20_snake_case/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../22_kebab_case/README.md)

</div>
