<div align="center">

# Naive Bayes Text Classifier

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 01 of 50 · Advanced**

Train a multinomial Naive Bayes model on labelled sentences.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Start of level](../README.md) · [Next →](../02_logistic_regression_classifier/README.md)

</div>

---

## ✨ What it does

Naive Bayes applies Bayes' theorem with a strong independence assumption. Despite its simplicity it is a strong baseline for text classification.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/01_naive_bayes_classifier
python naive_bayes_classifier.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Class priors: {'pos': 0.5, 'neg': 0.5}
Vocabulary size: 30
a wonderful and fun movie           predicted=pos  expected=pos
boring and awful                    predicted=neg  expected=neg
the acting was great                predicted=pos  expected=pos
i hated the dull plot               predicted=neg  expected=neg
Accuracy: 1.0
```

## 🔍 How it works

1. Tokenize the labelled training sentences.
2. Estimate class priors and smoothed word likelihoods.
3. Score the test sentences and report accuracy.

## 🧩 Key concepts

- **Bayes theorem**
- **Laplace smoothing**
- **Log probabilities**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add a new class or a few noisy examples and check whether accuracy holds up.

---

<div align="center">

[← Start of level](../README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../02_logistic_regression_classifier/README.md)

</div>
