<div align="center">

# Handle Negations

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 31 of 50 · Normal**

Show how negation flips the polarity of nearby words.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../30_senti_lexicon/README.md) · [Next →](../32_intensify_words/README.md)

</div>

---

## ✨ What it does

Not good is very different from good. This project compares raw lexicon scores with scores that respect a short negation window.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/31_negations
python negations.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
the service was good                               plain=+1 smart=+1
the service was not good                           plain=+1 smart=-1
the food was great but the room was not clean      plain=+2 smart=+0
```

## 🔍 How it works

1. Score each sentence with a plain lexicon.
2. Score again while flipping words after a negator.
3. Print both versions side by side.

## 🧩 Key concepts

- **Negation**
- **Polarity flipping**
- **Context windows**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../30_senti_lexicon/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../32_intensify_words/README.md)

</div>
