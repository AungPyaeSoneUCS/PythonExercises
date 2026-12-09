<div align="center">

# Transformer Encoder Block

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 50 of 50 · Advanced**

Build a mini encoder block with attention, FFN and layer norm.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../49_attention_numpy/README.md) · [End of level →](../README.md)

</div>

---

## ✨ What it does

A Transformer encoder block combines multi-head self-attention, a feed-forward network, residual connections and layer normalisation.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/50_transformer_encoder_numpy
python transformer_encoder_numpy.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
Tokens: ['<s>', 'the', 'cat', 'sat', '</s>']
Input shape: (1, 5, 8)
Output shape: (1, 5, 8)
Attention shape: (1, 2, 5, 5)

First head attention weights:
[[0.107 0.302 0.133 0.168 0.291]
 [0.306 0.114 0.252 0.199 0.129]
 [0.168 0.246 0.178 0.204 0.204]
 [0.204 0.202 0.2   0.205 0.189]
 [0.202 0.208 0.201 0.194 0.195]]

Output first token: [ 1.563 -1.733  1.1    0.179 -0.153 -0.725 -0.722  0.491]
Output norm per token: [2.828 2.828 2.828 2.828 2.828]
```

## 🔍 How it works

1. Implement scaled dot-product attention and split it into heads.
2. Add residual connections and layer normalisation.
3. Apply a position-wise feed-forward network and print the output.

## 🧩 Key concepts

- **Transformers**
- **Multi-head attention**
- **Residual connections**
- **Layer norm**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../49_attention_numpy/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [End of level →](../README.md)

</div>
