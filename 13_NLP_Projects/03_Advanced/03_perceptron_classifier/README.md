<div align="center">

# Perceptron Text Classifier

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 03 of 50 · Advanced**

Implement the classic mistake-driven perceptron for text.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../02_logistic_regression_classifier/README.md) · [Next →](../04_knn_text_classifier/README.md)

</div>

---

## ✨ What it does

The perceptron updates its weights only when it makes a mistake. It is one of the oldest and simplest online learning algorithms.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/03_perceptron_classifier
python perceptron_classifier.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary size: 18
Mistakes per epoch: [2, 1, 2, 0, 0, 0, 0, 0, 0, 0]
Strong positive words: [('amazing', 1.0), ('fun', 1.0), ('good', 1.0)]
Strong negative words: [('angry', -1.0), ('awful', -1.0), ('bad', -1.0)]
great happy        score=-1.0 predicted=-1 expected=1
terrible sad       score=-3.0 predicted=-1 expected=-1
excellent love     score=+0.0 predicted=1 expected=1
dull horrible      score=-3.0 predicted=-1 expected=-1
Accuracy: 0.75
```

## 🔍 How it works

1. Represent each sentence as a binary word vector.
2. Predict with the sign of the weighted sum.
3. Update weights on errors and repeat for several epochs.

## 🧩 Key concepts

- **Perceptron**
- **Online learning**
- **Linear classifiers**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add a new class or a few noisy examples and check whether accuracy holds up.

---

<div align="center">

[← Previous](../02_logistic_regression_classifier/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../04_knn_text_classifier/README.md)

</div>
