<div align="center">

# Document Embeddings

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 18 of 50 · Advanced**

Average word vectors into a vector for each document.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../17_subword_embeddings/README.md) · [Next →](../19_sentence_embeddings_sif/README.md)

</div>

---

## ✨ What it does

A simple document embedding is the average of its word vectors. Similar documents should end up with similar averaged vectors.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/18_doc_embeddings
python doc_embeddings.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
Vocabulary: 25
pets      vs vehicles  0.526
pets      vs travel    0.804
pets      vs mixed     0.246
vehicles  vs travel    0.850
vehicles  vs mixed     0.909
travel    vs mixed     0.557
```

## 🔍 How it works

1. Build co-occurrence word vectors with SVD.
2. Average the vectors of each document's words.
3. Compare documents with cosine similarity.

## 🧩 Key concepts

- **Document vectors**
- **Averaging**
- **Cosine similarity**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../17_subword_embeddings/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../19_sentence_embeddings_sif/README.md)

</div>
