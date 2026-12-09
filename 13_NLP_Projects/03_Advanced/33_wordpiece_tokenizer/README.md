<div align="center">

# WordPiece Tokenizer

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 33 of 50 · Advanced**

Segment words greedily using a subword vocabulary.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../32_bpe_tokenizer/README.md) · [Next →](../34_unigram_tokenizer/README.md)

</div>

---

## ✨ What it does

WordPiece splits unknown or rare words into known subword pieces. Continuation pieces are marked with a ## prefix.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/33_wordpiece_tokenizer
python wordpiece_tokenizer.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
natural        -> ['natural']  (1 pieces)
tokenizer      -> ['tokenizer']  (1 pieces)
unwanted       -> ['un', '##want', '##ed']  (3 pieces)
playfulness    -> ['play', '##ful', '##ness']  (3 pieces)
helplessly     -> ['help', '##less', '##ly']  (3 pieces)
readable       -> ['read', '##able']  (2 pieces)
language       -> ['language']  (1 pieces)
models         -> ['models']  (1 pieces)
pythonic       -> ['python', '[UNK]', '[UNK]']  (3 pieces)
Reconstructed 'tokenizer': tokenizer
```

## 🔍 How it works

1. Store whole words and subword pieces in a vocabulary.
2. Greedily match the longest prefix at each position.
3. Mark continuation pieces and handle unknown characters.

## 🧩 Key concepts

- **WordPiece**
- **Greedy matching**
- **Subword vocabulary**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../32_bpe_tokenizer/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../34_unigram_tokenizer/README.md)

</div>
