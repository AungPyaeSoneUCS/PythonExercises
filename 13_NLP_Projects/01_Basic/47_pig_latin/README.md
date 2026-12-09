<div align="center">

# Translate to Pig Latin

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 47 of 50 · Basic**

Move a word's leading consonants to the end and add ay.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../46_initials/README.md) · [Next →](../48_leetspeak/README.md)

</div>

---

## ✨ What it does

Pig Latin is a playful transformation with a clear rule: vowel-initial words gain way, consonant-initial words move their first cluster and gain ay.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/47_pig_latin
python pig_latin.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
English  : Natural language processing is fun
Pig Latin: Aturalnay anguagelay ocessingpray isway unfay
```

## 🔍 How it works

1. Check whether the word starts with a vowel.
2. If not, move the leading consonant cluster to the end.
3. Append way or ay and preserve capitalisation.

## 🧩 Key concepts

- **String slicing**
- **Vowel detection**
- **Rule-based transformation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../46_initials/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../48_leetspeak/README.md)

</div>
