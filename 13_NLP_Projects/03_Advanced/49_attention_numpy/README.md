<div align="center">

# Scaled Dot-Product Attention

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 49 of 50 · Advanced**

Implement attention with NumPy and inspect the weight matrix.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../48_phrase_translator/README.md) · [Next →](../50_transformer_encoder_numpy/README.md)

</div>

---

## ✨ What it does

Attention lets every position look at every other position. Queries and keys produce weights, and those weights mix the values into context vectors.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/49_attention_numpy
python attention_numpy.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
Tokens: ['the', 'cat', 'sat', 'on', 'mat']

Attention weights:
           the    cat    sat     on    mat
the      0.221  0.179  0.198  0.196  0.207
cat      0.160  0.258  0.196  0.202  0.184
sat      0.231  0.136  0.206  0.217  0.210
on       0.252  0.143  0.199  0.196  0.211
mat      0.248  0.150  0.198  0.195  0.210

Row sums: [1. 1. 1. 1. 1.]
Context shape: (5, 4)
First context vector: [-0.243  0.291  0.279  0.576]
```

## 🔍 How it works

1. Create query, key and value matrices.
2. Score every query against every key and scale by sqrt(d).
3. Apply softmax and multiply by the values to get context vectors.

## 🧩 Key concepts

- **Attention**
- **Softmax**
- **Context vectors**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../48_phrase_translator/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../50_transformer_encoder_numpy/README.md)

</div>
