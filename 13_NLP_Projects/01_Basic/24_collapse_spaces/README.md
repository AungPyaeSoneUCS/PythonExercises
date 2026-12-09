<div align="center">

# Collapse Repeated Spaces

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 24 of 50 · Basic**

Replace runs of spaces with a single clean space.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../23_remove_whitespace/README.md) · [Next →](../25_extract_emails/README.md)

</div>

---

## ✨ What it does

Scraped and user-written text often contains doubled spaces. Collapsing them gives predictable token counts and tidier output.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/24_collapse_spaces
python collapse_spaces.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Before: '  This    sentence   has     too many      spaces.   '
After : 'This sentence has too many spaces.'
Before length: 53  After length: 34
```

## 🔍 How it works

1. Match one or more whitespace characters.
2. Replace each run with a single space.
3. Trim the ends and print the result.

## 🧩 Key concepts

- **Regex quantifiers**
- **Whitespace cleanup**
- **Trimming**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../23_remove_whitespace/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../25_extract_emails/README.md)

</div>
