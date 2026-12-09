<div align="center">

# Caesar Cipher

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 49 of 50 · Basic**

Shift letters through the alphabet to encrypt and decrypt.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../48_leetspeak/README.md) · [Next →](../50_text_stats_summary/README.md)

</div>

---

## ✨ What it does

The Caesar cipher is one of the oldest encryption ideas. It is a neat way to practise modular arithmetic and character offsets.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/49_caesar_cipher
python caesar_cipher.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Plain     : Attack at dawn!
Encrypted : Dwwdfn dw gdzq!
Decrypted : Attack at dawn!
Round trip: True
```

## 🔍 How it works

1. For each letter, compute its alphabet index.
2. Add the shift modulo 26, preserving case.
3. Leave non-letters unchanged and decrypt by shifting back.

## 🧩 Key concepts

- **Modular arithmetic**
- **ord and chr**
- **Symmetric encryption**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../48_leetspeak/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../50_text_stats_summary/README.md)

</div>
