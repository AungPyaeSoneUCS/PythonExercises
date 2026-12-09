<div align="center">

# Named Entity Rules

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 40 of 50 · Normal**

Spot names and places from capitalisation patterns.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../39_chunk_noun_phrases/README.md) · [Next →](../41_regex_ner_dates/README.md)

</div>

---

## ✨ What it does

Before trained NER models, capitalisation and context were enough to find many names. This project extracts multi-word capitalised sequences.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/40_named_entity_rules
python named_entity_rules.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
ENTITY: Ada Lovelace
ENTITY: London
ENTITY: Charles Babbage
ENTITY: Difference Engine Later Ada
ENTITY: Analytical Engine The
ENTITY: Paris
Count: 6
```

## 🔍 How it works

1. Tokenize while preserving case.
2. Find runs of capitalised words.
3. Drop the first word of a sentence and keep the remaining entities.

## 🧩 Key concepts

- **Named entities**
- **Capitalisation**
- **Rule-based NER**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../39_chunk_noun_phrases/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../41_regex_ner_dates/README.md)

</div>
