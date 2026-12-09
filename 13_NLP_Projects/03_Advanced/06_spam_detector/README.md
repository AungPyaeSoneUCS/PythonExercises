<div align="center">

# Spam Detector

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 06 of 50 · Advanced**

Build a Naive Bayes spam filter and evaluate precision and recall.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../05_decision_tree_classifier/README.md) · [Next →](../07_sentiment_classifier/README.md)

</div>

---

## ✨ What it does

Spam filtering is the classic text classification problem. This project trains on labelled messages and measures precision, recall and F1.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/06_spam_detector
python spam_detector.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary size: 41
free prize click now           predicted=spam expected=spam
project meeting tomorrow       predicted=ham  expected=ham
claim your free gift           predicted=spam expected=spam
invoice attached for review    predicted=ham  expected=ham
urgent cash offer              predicted=spam expected=spam
lunch at noon                  predicted=ham  expected=ham
Confusion: TP=3 FP=0 FN=0 TN=3
Precision=1.000 Recall=1.000 F1=1.000
```

## 🔍 How it works

1. Tokenise the messages and estimate class-conditional word probabilities.
2. Score each test message with log probabilities.
3. Compare predictions with labels and compute precision, recall and F1.

## 🧩 Key concepts

- **Spam filtering**
- **Precision and recall**
- **F1 score**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add a new class or a few noisy examples and check whether accuracy holds up.

---

<div align="center">

[← Previous](../05_decision_tree_classifier/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../07_sentiment_classifier/README.md)

</div>
