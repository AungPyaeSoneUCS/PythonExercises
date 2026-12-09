<div align="center">

# GloVe-Style Embeddings

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 16 of 50 · Advanced**

Build dense vectors from weighted log co-occurrence counts.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../15_skipgram_embeddings/README.md) · [Next →](../17_subword_embeddings/README.md)

</div>

---

## ✨ What it does

GloVe learns embeddings from global co-occurrence statistics. This compact version takes logs of the counts, applies frequency weighting and uses SVD to obtain dense vectors.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/16_glove_style_embeddings
python glove_style_embeddings.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
Vocabulary: 17  Matrix shape: (17, 17)
Top singular values: [5.66 3.47 2.75 2.23 1.75]
Nearest to cat:
  dog      0.429
  mouse    0.401
  drinks   0.334
  chases   0.257
  likes    0.255
  eats     0.179
```

## 🔍 How it works

1. Count word co-occurrences inside a context window.
2. Convert counts to weighted log values.
3. Factorise the matrix with SVD and inspect nearest neighbours.

## 🧩 Key concepts

- **GloVe**
- **Co-occurrence**
- **Matrix factorisation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../15_skipgram_embeddings/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../17_subword_embeddings/README.md)

</div>
