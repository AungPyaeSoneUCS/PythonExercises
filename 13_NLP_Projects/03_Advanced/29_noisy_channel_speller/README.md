<div align="center">

# Noisy Channel Spell Corrector

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 29 of 50 · Advanced**

Rank spelling candidates by language and error probability.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../28_active_learning/README.md) · [Next →](../30_needleman_wunsch/README.md)

</div>

---

## ✨ What it does

The noisy channel model treats a typo as a corrupted version of a real word. It scores candidates with P(word) * P(typo | word).

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/29_noisy_channel_speller
python noisy_channel_speller.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary size: 20
langauge   -> language(-3.72)
projct     -> project(-5.64)
machin     -> machine(-4.33)
tokn       -> token(-5.33)
pipelne    -> pipeline(-6.33)
```

## 🔍 How it works

1. Estimate word probabilities from a corpus.
2. Generate edits-one candidates for the typo.
3. Rank candidates by log prior plus a channel score based on edit distance.

## 🧩 Key concepts

- **Noisy channel**
- **Edit candidates**
- **Language priors**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../28_active_learning/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../30_needleman_wunsch/README.md)

</div>
