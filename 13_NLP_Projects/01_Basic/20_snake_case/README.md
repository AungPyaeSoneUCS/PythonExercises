<div align="center">

# Convert to snake_case

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 20 of 50 · Basic**

Turn prose or camelCase into lower snake_case.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../19_title_case/README.md) · [Next →](../21_camel_case/README.md)

</div>

---

## ✨ What it does

snake_case is the dominant naming style for Python variables. This converter splits words on punctuation and case changes.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/20_snake_case
python snake_case.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Input: Natural Language Processing Projects
snake: natural_language_processing_projects
```

## 🔍 How it works

1. Replace non-alphanumeric runs with spaces.
2. Insert a space before internal capital letters.
3. Lowercase and join the parts with underscores.

## 🧩 Key concepts

- **Identifier conventions**
- **Regex look-arounds**
- **String joining**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../19_title_case/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../21_camel_case/README.md)

</div>
