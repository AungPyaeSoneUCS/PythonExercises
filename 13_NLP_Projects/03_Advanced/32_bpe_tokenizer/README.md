<div align="center">

# Byte Pair Encoding Tokenizer

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 32 of 50 · Advanced**

Learn subword merges from a corpus and tokenise with them.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../31_smith_waterman/README.md) · [Next →](../33_wordpiece_tokenizer/README.md)

</div>

---

## ✨ What it does

BPE starts with characters and repeatedly merges the most frequent adjacent pair. The learned merges split rare words into reusable subword units.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/32_bpe_tokenizer
python bpe_tokenizer.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
merge  1: 'l' + 'o' -> 'lo' (freq 9)
merge  2: 'lo' + 'w' -> 'low' (freq 9)
merge  3: 'n' + 'e' -> 'ne' (freq 9)
merge  4: 'ne' + 'w' -> 'new' (freq 9)
merge  5: 'e' + 'r' -> 'er' (freq 7)
merge  6: 'er' + '</w>' -> 'er</w>' (freq 7)
merge  7: 'w' + 'i' -> 'wi' (freq 6)
merge  8: 'wi' + 'd' -> 'wid' (freq 6)
merge  9: 'low' + '</w>' -> 'low</w>' (freq 5)
merge 10: 'e' + 's' -> 'es' (freq 4)
merge 11: 'es' + 't' -> 'est' (freq 4)
merge 12: 'est' + '</w>' -> 'est</w>' (freq 4)
lowest   -> ['low', 'est</w>']
newer    -> ['new', 'er</w>']
widest   -> ['wid', 'est</w>']
low      -> ['low</w>']
```

## 🔍 How it works

1. Represent each word as characters plus an end marker.
2. Count adjacent pairs and merge the most frequent one.
3. Apply the merge list to tokenise a new word.

## 🧩 Key concepts

- **Byte pair encoding**
- **Subword tokenisation**
- **Merge rules**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../31_smith_waterman/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../33_wordpiece_tokenizer/README.md)

</div>
