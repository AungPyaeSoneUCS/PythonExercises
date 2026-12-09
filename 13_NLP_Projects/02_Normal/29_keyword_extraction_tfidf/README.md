<div align="center">

# Keyword Extraction with TF-IDF

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 29 of 50 · Normal**

Pick the most distinctive keywords from one document.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../28_textrank_sentences/README.md) · [Next →](../30_senti_lexicon/README.md)

</div>

---

## ✨ What it does

Comparing one document with a background corpus highlights terms that are frequent here but uncommon elsewhere.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/29_keyword_extraction_tfidf
python keyword_extraction_tfidf.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
language     0.247
search       0.247
natural      0.123
processing   0.123
helps        0.123
engines      0.123
understand   0.123
queries      0.123
```

## 🔍 How it works

1. Build document frequencies from the background corpus.
2. Compute TF-IDF for the target document.
3. Print the highest scoring terms.

## 🧩 Key concepts

- **TF-IDF**
- **Keyword extraction**
- **Background corpus**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../28_textrank_sentences/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../30_senti_lexicon/README.md)

</div>
