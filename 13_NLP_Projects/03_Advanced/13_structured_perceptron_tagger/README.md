<div align="center">

# Structured Perceptron Tagger

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 13 of 50 · Advanced**

Train a sequence labeller with the structured perceptron.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../12_hmm_training_baum_welch/README.md) · [Next →](../14_beam_search_decoder/README.md)

</div>

---

## ✨ What it does

The structured perceptron predicts a whole tag sequence and updates weights whenever the predicted sequence differs from the gold one.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/13_structured_perceptron_tagger
python structured_perceptron_tagger.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
epoch 1: mistakes=3
epoch 2: mistakes=0
epoch 3: mistakes=0
epoch 4: mistakes=0
epoch 5: mistakes=0
epoch 6: mistakes=0
the/DET dog/NOUN runs/VERB
the/DET cat/NOUN sleeps/VERB
a/DET dog/NOUN sees/VERB the/DET cat/NOUN
a/DET cat/NOUN sees/VERB a/DET dog/NOUN
dogs/NOUN run/VERB
cats/NOUN sleep/VERB
Token accuracy: 1.0
```

## 🔍 How it works

1. Represent each token with word and neighbour features.
2. Decode the best tag sequence with Viterbi.
3. Update weights from gold-minus-predicted feature counts over several epochs.

## 🧩 Key concepts

- **Structured prediction**
- **Viterbi**
- **Discriminative training**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../12_hmm_training_baum_welch/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../14_beam_search_decoder/README.md)

</div>
