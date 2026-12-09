<div align="center">

# Train an HMM with Baum-Welch

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 12 of 50 · Advanced**

Estimate hidden Markov model parameters from observations only.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../11_hmm_pos_tagger/README.md) · [Next →](../13_structured_perceptron_tagger/README.md)

</div>

---

## ✨ What it does

Baum-Welch is the EM algorithm for HMMs. It alternates between computing expected state occupancies and re-estimating transition and emission probabilities.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/12_hmm_training_baum_welch
python hmm_training_baum_welch.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
iteration  1 log-likelihood=-13.3462
iteration  3 log-likelihood=-12.7810
iteration  6 log-likelihood=-12.5141
iteration  9 log-likelihood=-11.6427
iteration 12 log-likelihood=-10.3423
iteration 15 log-likelihood=-10.2795
Prior: [1.0, 0.0]
Transition:
   [0.0, 1.0]
   [0.526, 0.474]
Emission:
   [0.887, 0.0, 0.113]
   [0.0, 0.534, 0.466]
```

## 🔍 How it works

1. Initialise transition and emission tables.
2. Run forward-backward to compute expected counts.
3. Update the parameters and track the log-likelihood.

## 🧩 Key concepts

- **Baum-Welch**
- **Forward-backward**
- **Expectation maximisation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../11_hmm_pos_tagger/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../13_structured_perceptron_tagger/README.md)

</div>
