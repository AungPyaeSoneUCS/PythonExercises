<div align="center">

# Skip-Gram Word Embeddings

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 15 of 50 · Advanced**

Train word vectors with a NumPy skip-gram model.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../14_beam_search_decoder/README.md) · [Next →](../16_glove_style_embeddings/README.md)

</div>

---

## ✨ What it does

Skip-gram learns to predict context words from a centre word. Words used in similar contexts end up with similar vectors.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/15_skipgram_embeddings
python skipgram_embeddings.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
Vocabulary: 19  Dimension: 10
epoch   0 loss=2.9426
epoch 100 loss=2.1781
epoch 200 loss=2.1759
epoch 300 loss=2.1751
Nearest neighbours of 'cat':
  mouse    0.894
  meat     0.428
  dog      0.425
  fish     0.396
  water    0.308
  pet      0.296
```

## 🔍 How it works

1. Build centre-context pairs from a small corpus.
2. Train two embedding matrices with softmax and gradient descent.
3. Compare learned vectors with cosine similarity.

## 🧩 Key concepts

- **Word2vec**
- **Skip-gram**
- **Softmax**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../14_beam_search_decoder/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../16_glove_style_embeddings/README.md)

</div>
