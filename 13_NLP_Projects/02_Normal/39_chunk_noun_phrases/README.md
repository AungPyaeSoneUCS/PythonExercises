<div align="center">

# Chunk Noun Phrases

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 39 of 50 · Normal**

Group determiners, adjectives and nouns into phrases.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../38_pos_tag_rules/README.md) · [Next →](../40_named_entity_rules/README.md)

</div>

---

## ✨ What it does

Chunking turns a flat tag sequence into meaningful units. A noun-phrase chunk is usually an optional determiner, optional adjectives and one or more nouns.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/39_chunk_noun_phrases
python chunk_noun_phrases.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
the quick brown fox
a small rabbit
the old wooden bridge
Phrases: 3
```

## 🔍 How it works

1. Tag each token with the rule-based tagger.
2. Match the pattern DET? ADJ* NOUN+ across the sentence.
3. Print each matched phrase.

## 🧩 Key concepts

- **Chunking**
- **Noun phrases**
- **Pattern matching**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../38_pos_tag_rules/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../40_named_entity_rules/README.md)

</div>
