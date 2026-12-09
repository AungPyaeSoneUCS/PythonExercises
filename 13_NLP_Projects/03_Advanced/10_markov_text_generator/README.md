<div align="center">

# Markov Chain Text Generator

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 10 of 50 · Advanced**

Generate new sentences from an order-two Markov chain.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../09_trigram_backoff_model/README.md) · [Next →](../11_hmm_pos_tagger/README.md)

</div>

---

## ✨ What it does

A Markov chain stores which words tend to follow a given context. Walking the chain randomly produces new text with the style of the corpus.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/10_markov_text_generator
python markov_text_generator.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Tokens: 54
Unique contexts: 44
Sample 1: . the green valley.
Sample 3: . birds sing in the morning and the river carries their songs.
Sample 11: the evening the valley is full of quiet birds.
Possible next words after ('the', 'quiet') : {'river': 1}
```

## 🔍 How it works

1. Build a dictionary from two-word contexts to following words.
2. Pick a seed context and repeatedly sample a next word.
3. Stop at a sentence boundary or a length limit.

## 🧩 Key concepts

- **Markov chains**
- **Random sampling**
- **Text generation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../09_trigram_backoff_model/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../11_hmm_pos_tagger/README.md)

</div>
