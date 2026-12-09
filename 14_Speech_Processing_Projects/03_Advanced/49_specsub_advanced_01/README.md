<div align="center">

# Spectral Subtraction 01

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 49 of 50 - 🚀 Advanced**

Reduce noise with spectral subtraction variant 1.

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../48_hmm_advanced_04/README.md) · [Next ->](../50_specsub_advanced_02/README.md)

</div>

---

## What it does

Reduce noise with spectral subtraction variant 1. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/03_Advanced/49_specsub_advanced_01
python specsub_advanced_01.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Frames: 61
Noise floor mean: 2.4204
Enhanced spectrogram max: 5.21
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

Spectral subtraction | Denoising | STFT

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../48_hmm_advanced_04/README.md) · [Next ->](../50_specsub_advanced_02/README.md)

</div>
