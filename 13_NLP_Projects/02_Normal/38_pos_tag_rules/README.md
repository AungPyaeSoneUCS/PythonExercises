<div align="center">

# Rule-Based POS Tagging

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 38 of 50 · Normal**

Assign parts of speech with lexicons and suffix rules.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../37_syllable_counter_advanced/README.md) · [Next →](../39_chunk_noun_phrases/README.md)

</div>

---

## ✨ What it does

Before statistical taggers, rule-based taggers used closed-class word lists and morphology. This project tags a sentence with a compact rule set.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/38_pos_tag_rules
python pos_tag_rules.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
The        DET
quick      NOUN
brown      NOUN
foxes      NOUN
jumped     VERB
over       PREP
the        DET
lazy       NOUN
dogs       NOUN
and        CONJ
ran        VERB
quickly    ADV
```

## 🔍 How it works

1. Tokenize the sentence and lowercase each token.
2. Check closed-class lists, then suffix rules, then default to noun.
3. Print each token with its tag.

## 🧩 Key concepts

- **Part-of-speech tags**
- **Closed classes**
- **Morphological rules**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../37_syllable_counter_advanced/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../39_chunk_noun_phrases/README.md)

</div>
