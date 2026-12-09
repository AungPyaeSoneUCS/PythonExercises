<div align="center">

# Fuzzy String Matching

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 13 of 50 · Normal**

Rank candidate strings by how closely they match a query.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../12_longest_common_substring/README.md) · [Next →](../14_spell_suggest/README.md)

</div>

---

## ✨ What it does

The standard library's difflib provides a fast similarity ratio. It is enough for command suggestions, typo hints and simple record matching.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/13_fuzzy_match
python fuzzy_match.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Query: langauge
  language     0.875
  league       0.714
  luggage      0.667
  languid      0.667
  linguistics  0.421
  message      0.400
Closest: ['language', 'languid']
```

## 🔍 How it works

1. Compare the query with every candidate.
2. Compute a similarity ratio and keep the closest matches.
3. Print the ranks and scores.

## 🧩 Key concepts

- **difflib**
- **SequenceMatcher**
- **Ranking**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Test the metric on near-duplicate and unrelated sentences to see the contrast.

---

<div align="center">

[← Previous](../12_longest_common_substring/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../14_spell_suggest/README.md)

</div>
