<div align="center">

# Logistic Regression Classifier

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 02 of 50 · Advanced**

Train a logistic regression sentiment model with gradient descent.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../01_naive_bayes_classifier/README.md) · [Next →](../03_perceptron_classifier/README.md)

</div>

---

## ✨ What it does

Logistic regression learns a weight per feature and produces a probability. It is a transparent, fast baseline for binary text classification.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/02_logistic_regression_classifier
python logistic_regression_classifier.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary size: 30
epoch   0 loss=0.6931
epoch  50 loss=0.2170
epoch 100 loss=0.1179
epoch 150 loss=0.0795
epoch 200 loss=0.0595
epoch 250 loss=0.0474
epoch 299 loss=0.0395
Top positive weights:
  amazing      +1.072
  best         +1.072
  brilliant    +1.072
  delightful   +1.072
great fun            p=0.895 predicted=1 expected=1
awful boring         p=0.105 predicted=0 expected=0
pleasant delight     p=0.745 predicted=1 expected=1
nasty horrible       p=0.105 predicted=0 expected=0
Accuracy: 1.0
```

## 🔍 How it works

1. Build a binary bag-of-words vocabulary from the training data.
2. Initialise weights and run gradient descent on log loss.
3. Report the loss curve and accuracy on test sentences.

## 🧩 Key concepts

- **Logistic regression**
- **Gradient descent**
- **Sigmoid**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add a new class or a few noisy examples and check whether accuracy holds up.

---

<div align="center">

[← Previous](../01_naive_bayes_classifier/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../03_perceptron_classifier/README.md)

</div>
