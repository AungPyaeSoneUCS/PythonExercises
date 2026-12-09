<div align="center">

# Letter Frequency Ranking

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 35 of 50 · Basic**

Rank letters by frequency and show their share of the text.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../34_word_length_histogram/README.md) · [Next →](../36_starts_with_letter/README.md)

</div>

---

## ✨ What it does

Letter frequency is a fingerprint of a language. The same technique powers substitution-cipher cracking and simple stylometry.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/35_letter_frequency
python letter_frequency.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
 1. o   8   8.2%
 2. e   7   7.2%
 3. u   6   6.2%
 4. i   6   6.2%
 5. t   4   4.1%
 6. h   4   4.1%
 7. r   4   4.1%
 8. a   4   4.1%
 9. q   3   3.1%
10. c   3   3.1%
11. k   3   3.1%
12. b   3   3.1%
13. w   3   3.1%
14. n   3   3.1%
15. f   3   3.1%
16. x   3   3.1%
17. j   3   3.1%
18. m   3   3.1%
19. p   3   3.1%
20. s   3   3.1%
21. v   3   3.1%
22. l   3   3.1%
23. z   3   3.1%
24. y   3   3.1%
25. d   3   3.1%
26. g   3   3.1%
```

## 🔍 How it works

1. Keep alphabetic characters and lowercase them.
2. Count each letter and sort by frequency.
3. Print the rank, letter, count and percentage.

## 🧩 Key concepts

- **Frequency analysis**
- **Sorting**
- **Percentages**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../34_word_length_histogram/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../36_starts_with_letter/README.md)

</div>
