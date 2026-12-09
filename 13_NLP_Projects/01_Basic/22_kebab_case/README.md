<div align="center">

# Convert to kebab-case

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 22 of 50 · Basic**

Produce a URL-friendly kebab-case slug.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../21_camel_case/README.md) · [Next →](../23_remove_whitespace/README.md)

</div>

---

## ✨ What it does

kebab-case uses hyphens between lowercase words and is common in URLs, CSS classes and file names.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/22_kebab_case
python kebab_case.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Input: Build a Natural Language Processing Pipeline!
kebab: build-a-natural-language-processing-pipeline
```

## 🔍 How it works

1. Remove characters that are unsafe in a slug.
2. Split the remaining text into words.
3. Join the words with hyphens.

## 🧩 Key concepts

- **Slugs**
- **URL-safe names**
- **Sanitisation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../21_camel_case/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../23_remove_whitespace/README.md)

</div>
