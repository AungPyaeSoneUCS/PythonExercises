<div align="center">

# Reverse Each Word

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 16 of 50 · Basic**

Flip the letters inside every word while keeping word order.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../15_count_syllables/README.md) · [Next →](../17_reverse_sentence/README.md)

</div>

---

## ✨ What it does

Reversing each word is a playful string exercise that practises slicing, splitting and joining.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/16_reverse_words
python reverse_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Original: Natural language processing is easier than it looks
Reversed: larutaN egaugnal gnissecorp si reisae naht ti skool
Round trip: True
```

## 🔍 How it works

1. Split the sentence into words.
2. Apply Python slicing with a step of -1 to each word.
3. Join the reversed words back into a sentence.

## 🧩 Key concepts

- **String slicing**
- **split and join**
- **Immutability**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../15_count_syllables/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../17_reverse_sentence/README.md)

</div>
