<div align="center">

# Mel Advanced 10

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 10 of 50 - 🚀 Advanced**

Compute 42 log-Mel bands for speech features.

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../09_mel_advanced_09/README.md) · [Next ->](../11_pitch_advanced_01/README.md)

</div>

---

## What it does

Compute 42 log-Mel bands for speech features. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/03_Advanced/10_mel_advanced_10
python mel_advanced_10.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
FFT bins: 257
Mel bands: 42
Log-mel first 5: [1.946, 1.946, 1.946, 1.946, 1.946]
Log-mel range: 1.792 1.946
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

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../09_mel_advanced_09/README.md) · [Next ->](../11_pitch_advanced_01/README.md)

</div>
