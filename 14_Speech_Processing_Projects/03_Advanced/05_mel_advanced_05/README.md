<div align="center">

# Mel Advanced 05

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 5 of 50 - 🚀 Advanced**

Compute 27 log-Mel bands for speech features.

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../04_mel_advanced_04/README.md) · [Next ->](../06_mel_advanced_06/README.md)

</div>

---

## What it does

Compute 27 log-Mel bands for speech features. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/03_Advanced/05_mel_advanced_05
python mel_advanced_05.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
FFT bins: 257
Mel bands: 27
Log-mel first 5: [2.303, 2.303, 2.303, 2.303, 2.303]
Log-mel range: 2.197 2.303
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

Mel scale | Filterbank | Features

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Sweep the cutoff or filter order and compare the before/after energy.

---

<div align="center">

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../04_mel_advanced_04/README.md) · [Next ->](../06_mel_advanced_06/README.md)

</div>
