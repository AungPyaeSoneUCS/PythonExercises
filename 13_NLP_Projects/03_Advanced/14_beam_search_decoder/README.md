<div align="center">

# Beam Search Decoder

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 14 of 50 · Advanced**

Decode the highest scoring sequence with beam search.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../13_structured_perceptron_tagger/README.md) · [Next →](../15_skipgram_embeddings/README.md)

</div>

---

## ✨ What it does

Beam search keeps the k best partial sequences at every step instead of exploring every possible path. It is used in translation, speech and text generation.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/14_beam_search_decoder
python beam_search_decoder.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Step 1:
   -0.511  <s> the
   -1.204  <s> a
   -2.303  <s> cat
Step 2:
   -1.204  <s> the cat
   -1.715  <s> the dog
   -1.897  <s> a cat
Step 3:
   -1.561  <s> the cat sat
   -2.071  <s> the dog sat
   -2.254  <s> a cat sat
Step 4:
   -1.561  <s> the cat sat </s>
   -2.071  <s> the dog sat </s>
   -2.254  <s> a cat sat </s>
Best sequence: <s> the cat sat </s>
Best log probability: -1.561
```

## 🔍 How it works

1. Represent step-by-step token probabilities as a table.
2. Expand each beam with every possible next token.
3. Keep the best k sequences and return the highest scoring complete path.

## 🧩 Key concepts

- **Beam search**
- **Sequence decoding**
- **Search strategies**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../13_structured_perceptron_tagger/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../15_skipgram_embeddings/README.md)

</div>
