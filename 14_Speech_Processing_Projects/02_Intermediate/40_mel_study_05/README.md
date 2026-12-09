<div align="center">

# Mel Study 05

![Level](https://img.shields.io/badge/Level-Intermediate-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 40 of 50 - ⚙️ Intermediate**

Build a 35-band Mel filterbank.

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../39_mel_study_04/README.md) · [Next ->](../41_fft_study_01/README.md)

</div>

---

## What it does

Build a 35-band Mel filterbank. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/02_Intermediate/40_mel_study_05
python mel_study_05.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
FFT bins: 257
Mel bands: 35
Log-mel first 5: [2.079, 2.079, 2.079, 2.079, 2.079]
Log-mel range: 1.946 2.079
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

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../39_mel_study_04/README.md) · [Next ->](../41_fft_study_01/README.md)

</div>
