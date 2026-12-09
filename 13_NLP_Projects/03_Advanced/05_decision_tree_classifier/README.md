<div align="center">

# Decision Tree Text Classifier

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 05 of 50 · Advanced**

Grow a small decision tree using information gain.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../04_knn_text_classifier/README.md) · [Next →](../06_spam_detector/README.md)

</div>

---

## ✨ What it does

A decision tree asks yes/no questions about word presence. Information gain chooses the word that best separates the classes at each step.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/05_decision_tree_classifier
python decision_tree_classifier.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Decision tree:
awful? (gain=0.236)
  yes:
    -> neg
  no:
    fun? (gain=0.204)
      yes:
        -> pos
      no:
        amazing? (gain=0.191)
          yes:
            -> pos
          no:
            -> neg
great story      predicted=neg  expected=pos
boring waste     predicted=neg  expected=neg
fun film         predicted=pos  expected=pos
hated film       predicted=neg  expected=neg
Accuracy: 0.75
```

## 🔍 How it works

1. Convert each document into a set of word features.
2. Compute entropy and information gain for every candidate word.
3. Split recursively until pure or the depth limit is reached.

## 🧩 Key concepts

- **Entropy**
- **Information gain**
- **Recursive partitioning**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add a new class or a few noisy examples and check whether accuracy holds up.

---

<div align="center">

[← Previous](../04_knn_text_classifier/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../06_spam_detector/README.md)

</div>
