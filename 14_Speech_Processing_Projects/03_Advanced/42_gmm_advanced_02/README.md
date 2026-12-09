<div align="center">

# GMM Advanced 02

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 42 of 50 - 🚀 Advanced**

Score energy observations with a 2-component GMM variant 2.

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../41_gmm_advanced_01/README.md) · [Next ->](../43_gmm_advanced_03/README.md)

</div>

---

## What it does

Score energy observations with a 2-component GMM variant 2. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/03_Advanced/42_gmm_advanced_02
python gmm_advanced_02.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
x 0.008 -> comp 0
x 0.012 -> comp 0
x 0.18 -> comp 1
x 0.25 -> comp 1
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

GMM | Likelihood | Modeling

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../41_gmm_advanced_01/README.md) · [Next ->](../43_gmm_advanced_03/README.md)

</div>
