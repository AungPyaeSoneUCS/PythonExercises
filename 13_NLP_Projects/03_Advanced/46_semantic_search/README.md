<div align="center">

# Semantic Search with LSA

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 46 of 50 · Advanced**

Search documents in a reduced latent semantic space.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../45_retrieval_qa/README.md) · [Next →](../47_intent_chatbot/README.md)

</div>

---

## ✨ What it does

Latent semantic analysis compresses a TF-IDF matrix with SVD. Queries and documents are compared in the reduced space, which captures synonymy better than raw term matching.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/46_semantic_search
python semantic_search.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
Query: pet food and drink
  1.000  the cat drinks milk and eats fish
  1.000  the dog drinks water and eats meat
  1.000  cars and buses drive on the road

Query: vehicle transport
  0.000  machine learning models need clean data
  0.000  python is a popular programming language
  0.000  search engines rank documents for queries

Query: text and search models
  0.742  language models learn from text data
  0.734  machine learning models need clean data
  0.477  cars and buses drive on the road

Explained variance ratio: [0.173 0.163 0.151 0.142]
```

## 🔍 How it works

1. Build a TF-IDF document-term matrix.
2. Reduce it with truncated SVD.
3. Project each query and rank documents by cosine similarity.

## 🧩 Key concepts

- **Latent semantic analysis**
- **SVD**
- **Semantic search**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../45_retrieval_qa/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../47_intent_chatbot/README.md)

</div>
