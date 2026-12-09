<div align="center">

# Subword Character Embeddings

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 17 of 50 · Advanced**

Represent words by hashing their character n-grams.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../16_glove_style_embeddings/README.md) · [Next →](../18_doc_embeddings/README.md)

</div>

---

## ✨ What it does

Subword embeddings capture morphology, so cats and catty share information. Hashing character n-grams into fixed buckets keeps the implementation compact.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/17_subword_embeddings
python subword_embeddings.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Dimensions: 32  N-gram size: 3
Example n-grams for 'cat': ['<ca', 'cat', 'at>']

Closest to 'cat':
  cats         0.816
  catty        0.516
  language     0.204
  languages    0.192

Closest to 'dog':
  dogs         0.730
  runner       0.289
  linguistics  0.174
  runs         0.000

Closest to 'running':
  runner       0.447
  runs         0.224
  python       0.183
  pythons      0.169

Closest to 'language':
  languages    0.825
  pythons      0.267
  cats         0.250
  cat          0.204
```

## 🔍 How it works

1. Pad each word with boundary markers.
2. Extract all character n-grams of length three.
3. Hash each n-gram into a vector and compare related words.

## 🧩 Key concepts

- **Subwords**
- **Character n-grams**
- **Feature hashing**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../16_glove_style_embeddings/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../18_doc_embeddings/README.md)

</div>
