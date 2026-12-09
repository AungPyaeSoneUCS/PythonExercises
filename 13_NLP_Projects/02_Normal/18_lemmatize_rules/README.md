<div align="center">

# Rule-Based Lemmatisation

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 18 of 50 · Normal**

Map inflected words to a dictionary-style base form.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../17_stem_words/README.md) · [Next →](../19_stopword_filter_custom/README.md)

</div>

---

## ✨ What it does

Lemmatisation returns a valid dictionary word, unlike stemming. This version combines an irregular-word table with regular suffix rules.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/18_lemmatize_rules
python lemmatize_rules.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
the        -> the
children   -> child
were       -> be
running    -> run
and        -> and
the        -> the
mice       -> mouse
were       -> be
eating     -> eat
better     -> good
apples     -> appl
```

## 🔍 How it works

1. Look the token up in the irregular table first.
2. Otherwise apply simple plural and verb-ending rules.
3. Return the base form and print the mapping.

## 🧩 Key concepts

- **Lemmatisation**
- **Irregular forms**
- **Base forms**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../17_stem_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../19_stopword_filter_custom/README.md)

</div>
