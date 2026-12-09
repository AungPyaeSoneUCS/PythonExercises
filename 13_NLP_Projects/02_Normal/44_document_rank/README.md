<div align="center">

# Rank Documents for a Query

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 44 of 50 · Normal**

Score a small document collection against a search query.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../43_sentence_similarity/README.md) · [Next →](../45_bm25_score/README.md)

</div>

---

## ✨ What it does

A vector-space search engine turns the query into a TF-IDF vector and ranks documents by cosine similarity.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/44_document_rank
python document_rank.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
0.1742  Document 4: search engines rank documents using query relevance
0.1332  Document 1: natural language processing helps computers understand text
0.1065  Document 3: language models predict the next token in a sentence
0.0000  Document 2: computer vision helps computers understand images
```

## 🔍 How it works

1. Tokenize the query and documents.
2. Compute TF-IDF vectors over the shared vocabulary.
3. Sort documents by cosine similarity to the query.

## 🧩 Key concepts

- **Vector space model**
- **Search ranking**
- **TF-IDF**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Test the metric on near-duplicate and unrelated sentences to see the contrast.

---

<div align="center">

[← Previous](../43_sentence_similarity/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../45_bm25_score/README.md)

</div>
