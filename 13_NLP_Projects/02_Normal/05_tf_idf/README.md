<div align="center">

# TF-IDF Ranking

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 05 of 50 · Normal**

Score terms by how important they are to each document.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../04_collocations_pmi/README.md) · [Next →](../06_cosine_similarity/README.md)

</div>

---

## ✨ What it does

TF-IDF rewards terms that are frequent in one document but rare across the corpus. It is a classic baseline for search and keyword extraction.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/05_tf_idf
python tf_idf.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Document 1:
  the        0.300
  cat        0.258
  sat        0.169
  on         0.169
  mat        0.169
Document 2:
  dog        0.286
  the        0.222
  played     0.188
  with       0.188
  another    0.188
Document 3:
  the        0.300
  became     0.169
  friends    0.169
  cat        0.129
  and        0.129
```

## 🔍 How it works

1. Tokenize each document and compute term frequencies.
2. Compute inverse document frequency for every term.
3. Multiply, rank and print the top terms per document.

## 🧩 Key concepts

- **Term frequency**
- **Inverse document frequency**
- **Corpus statistics**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../04_collocations_pmi/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../06_cosine_similarity/README.md)

</div>
