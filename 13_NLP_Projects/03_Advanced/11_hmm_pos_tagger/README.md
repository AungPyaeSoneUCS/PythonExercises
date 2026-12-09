<div align="center">

# HMM Part-of-Speech Tagger

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 11 of 50 · Advanced**

Decode the best tag sequence with the Viterbi algorithm.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../10_markov_text_generator/README.md) · [Next →](../12_hmm_training_baum_welch/README.md)

</div>

---

## ✨ What it does

A hidden Markov model treats tags as hidden states and words as observations. Viterbi finds the most probable tag sequence efficiently.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/11_hmm_pos_tagger
python hmm_pos_tagger.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
the    -> DET   (DET=-1.05, NOUN=-6.21, VERB=-6.91)
dog    -> NOUN  (DET=-6.35, NOUN=-2.19, VERB=-5.88)
sees   -> VERB  (DET=-7.31, NOUN=-5.41, VERB=-3.11)
a      -> DET   (DET=-4.53, NOUN=-8.91, VERB=-10.01)
cat    -> NOUN  (DET=-10.34, NOUN=-5.72, VERB=-9.04)
Tag sequence: DET NOUN VERB DET NOUN
```

## 🔍 How it works

1. Define start, transition and emission probabilities.
2. Fill a Viterbi table column by column.
3. Backtrack through the table to recover the best tags.

## 🧩 Key concepts

- **Hidden Markov models**
- **Viterbi**
- **Sequence labelling**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../10_markov_text_generator/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../12_hmm_training_baum_welch/README.md)

</div>
