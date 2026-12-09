<div align="center">

# Filter Study 05

![Level](https://img.shields.io/badge/Level-Intermediate-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 33 of 50 - ⚙️ Intermediate**

Apply a low-pass FIR filter with 1400 Hz cutoff.

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../32_filter_study_04/README.md) · [Next ->](../34_filter_study_06/README.md)

</div>

---

## What it does

Apply a low-pass FIR filter with 1400 Hz cutoff. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/02_Intermediate/33_filter_study_05
python filter_study_05.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Cutoff Hz: 1400
Kernel length: 101
Input RMS: 0.7906
Output RMS: 0.7071
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

FIR filtering | Low-pass | Noise reduction

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Sweep the cutoff or filter order and compare the before/after energy.

---

<div align="center">

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../32_filter_study_04/README.md) · [Next ->](../34_filter_study_06/README.md)

</div>
