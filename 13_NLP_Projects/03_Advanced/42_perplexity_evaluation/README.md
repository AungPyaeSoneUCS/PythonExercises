<div align="center">

# Perplexity Evaluation

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 42 of 50 · Advanced**

Compare unigram and bigram language models on held-out text.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../41_text_augmentation/README.md) · [Next →](../43_mmr_summarizer/README.md)

</div>

---

## ✨ What it does

Perplexity measures how surprised a language model is by unseen text. Lower perplexity means the model assigns higher probability to real sentences.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/42_perplexity_evaluation
python perplexity_evaluation.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Training vocabulary: 14
the cat sat on the log           unigram= 11.42 bigram=  5.80
the dog chased the cat           unigram= 10.31 bigram=  7.63
a cat and a dog played           unigram= 17.80 bigram= 10.40
Held-out unigram perplexity: 12.96
Held-out bigram perplexity : 7.72
```

## 🔍 How it works

1. Train unigram and bigram models on the training sentences.
2. Score a held-out set with add-one smoothing.
3. Compare per-token perplexity for both models.

## 🧩 Key concepts

- **Perplexity**
- **Language model evaluation**
- **Smoothing**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../41_text_augmentation/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../43_mmr_summarizer/README.md)

</div>
