<div align="center">

# Soundex Phonetic Code

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 48 of 50 · Normal**

Encode surnames by how they sound rather than how they are spelt.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../47_transliterate_text/README.md) · [Next →](../49_metaphone_simple/README.md)

</div>

---

## ✨ What it does

Soundex keeps the first letter and maps consonants to digits, dropping vowels and duplicate sounds. It was used for census name matching.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/48_soundex
python soundex.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Robert     R163
Rupert     R163
Rubin      R150
Ashcraft   A261
Ashcroft   A261
Tymczak    T522
Honeyman   H555
```

## 🔍 How it works

1. Uppercase the name and keep letters only.
2. Map consonants to Soundex digits and collapse repeats.
3. Keep the first letter plus three digits.

## 🧩 Key concepts

- **Phonetic algorithms**
- **Soundex**
- **Name matching**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../47_transliterate_text/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../49_metaphone_simple/README.md)

</div>
