<div align="center">

# Transliterate Accented Text

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 47 of 50 · Normal**

Convert accented characters to plain ASCII equivalents.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../46_language_detect/README.md) · [Next →](../48_soundex/README.md)

</div>

---

## ✨ What it does

Transliteration makes text easier to search and compare across systems. Unicode normalisation separates accents so they can be removed.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/47_transliterate_text
python transliterate_text.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Original: Caf� na�ve r�sum� � Stra�e, �sir, sm�rrebr�d, d�j� vu
ASCII   : Cafe naive resume � Strasse, AEsir, smorrebrod, deja vu
Still non-ASCII: ['�']
```

## 🔍 How it works

1. Normalise the text with NFKD decomposition.
2. Drop combining marks and apply special-case replacements.
3. Print the ASCII-friendly result.

## 🧩 Key concepts

- **Unicode normalisation**
- **Combining marks**
- **ASCII folding**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../46_language_detect/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../48_soundex/README.md)

</div>
