<div align="center">

# Nearest Feature Match

![Level](https://img.shields.io/badge/Level-Intermediate-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 49 of 50 - ⚙️ Intermediate**

Classify a feature vector by nearest template.

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../48_pitch_autocorr_01/README.md) · [Next ->](../50_nearest_feature_02/README.md)

</div>

---

## What it does

Classify a feature vector by nearest template. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/02_Intermediate/49_nearest_feature_01
python nearest_feature_01.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Query: [0.18, 900.0]
low distance= 700.0
high distance= 1100.0
Nearest: low
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

Nearest neighbor | Features | Classification

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../48_pitch_autocorr_01/README.md) · [Next ->](../50_nearest_feature_02/README.md)

</div>
