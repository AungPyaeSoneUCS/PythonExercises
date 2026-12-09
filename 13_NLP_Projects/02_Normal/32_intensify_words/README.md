<div align="center">

# Weight Intensifiers

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 32 of 50 · Normal**

Boost or dampen sentiment with nearby intensifier words.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../31_negations/README.md) · [Next →](../33_readability_flesch/README.md)

</div>

---

## ✨ What it does

Words such as very and extremely increase intensity, while slightly and barely reduce it. A small modifier table captures this effect.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/32_intensify_words
python intensify_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
the film was good                   score=+1.00
the film was very good              score=+1.60
the film was slightly good          score=+0.50
the film was extremely bad          score=-2.00
the film was barely bad             score=-0.30
```

## 🔍 How it works

1. Scan the sentence for sentiment words.
2. Look at the previous token for an intensifier or dampener.
3. Multiply the sentiment weight accordingly.

## 🧩 Key concepts

- **Intensifiers**
- **Modifier scope**
- **Weighted sentiment**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../31_negations/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../33_readability_flesch/README.md)

</div>
