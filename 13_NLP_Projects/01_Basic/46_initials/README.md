<div align="center">

# Extract Name Initials

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 46 of 50 · Basic**

Turn a full name into neatly spaced initials.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../45_acronym_builder/README.md) · [Next →](../47_pig_latin/README.md)

</div>

---

## ✨ What it does

Initial extraction is a tiny but common data-cleaning task for contact lists and author names.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/46_initials
python initials.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Name    : Ada Lovelace Byron
Initials: A. L. B.
```

## 🔍 How it works

1. Split the name into parts.
2. Take the first letter of each part.
3. Uppercase and join the initials with dots.

## 🧩 Key concepts

- **Name parsing**
- **First letters**
- **Formatting**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../45_acronym_builder/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../47_pig_latin/README.md)

</div>
