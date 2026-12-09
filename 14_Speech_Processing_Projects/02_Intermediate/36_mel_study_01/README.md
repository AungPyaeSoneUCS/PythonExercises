<div align="center">

# Mel Study 01

![Level](https://img.shields.io/badge/Level-Intermediate-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 36 of 50 - ⚙️ Intermediate**

Build a 15-band Mel filterbank.

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../35_filter_study_07/README.md) · [Next ->](../37_mel_study_02/README.md)

</div>

---

## What it does

Build a 15-band Mel filterbank. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/02_Intermediate/36_mel_study_01
python mel_study_01.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
FFT bins: 257
Mel bands: 15
Log-mel first 5: [2.89, 2.89, 2.833, 2.833, 2.833]
Log-mel range: 2.833 2.89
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

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../35_filter_study_07/README.md) · [Next ->](../37_mel_study_02/README.md)

</div>
