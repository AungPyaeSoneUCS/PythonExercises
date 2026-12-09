<div align="center">

# Detect Language with Stopwords

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 46 of 50 · Normal**

Identify English, Spanish, French or German from function words.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../45_bm25_score/README.md) · [Next →](../47_transliterate_text/README.md)

</div>

---

## ✨ What it does

Function words are highly frequent and language-specific. Counting how many known stopwords appear gives a simple but effective detector for short texts.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/46_language_detect
python language_detect.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
english   -> english   (english=0.50, french=0.00, german=0.00, spanish=0.00)
spanish   -> spanish   (english=0.00, french=0.00, german=0.00, spanish=0.40)
french    -> french    (english=0.00, french=0.50, german=0.00, spanish=0.10)
german    -> german    (english=0.00, french=0.00, german=0.50, spanish=0.00)
```

## 🔍 How it works

1. Define a small stopword set for each language.
2. Tokenize the input and count overlaps per language.
3. Return the language with the highest normalised score.

## 🧩 Key concepts

- **Language identification**
- **Stopwords**
- **Profile scoring**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../45_bm25_score/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../47_transliterate_text/README.md)

</div>
