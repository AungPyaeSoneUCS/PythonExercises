<div align="center">

# BM25 Ranking

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 45 of 50 · Normal**

Rank documents with the BM25 retrieval formula.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../44_document_rank/README.md) · [Next →](../46_language_detect/README.md)

</div>

---

## ✨ What it does

BM25 improves on plain TF-IDF by saturating term frequency and normalising for document length. It remains a strong search baseline.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/45_bm25_score
python bm25_score.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
1.2261  a cat and a dog became friends in the park
0.7715  the cat sat on the mat
0.6462  the dog played in the park with a ball
0.0000  language models predict the next token
```

## 🔍 How it works

1. Compute document frequencies and average length.
2. For each query term, apply the BM25 term formula.
3. Sum the term scores and rank the documents.

## 🧩 Key concepts

- **BM25**
- **Term saturation**
- **Length normalisation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Test the metric on near-duplicate and unrelated sentences to see the contrast.

---

<div align="center">

[← Previous](../44_document_rank/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../46_language_detect/README.md)

</div>
