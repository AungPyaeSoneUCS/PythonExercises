<div align="center">

# Normalize to Target RMS

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 49 of 50 - 🌱 Basic**

Scale signal to a target RMS level.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../48_phase_shift/README.md) · [Next ->](../50_aliasing_demo/README.md)

</div>

---

## What it does

RMS normalization is common for consistent loudness.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/49_normalize_rms
python normalize_rms.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Original RMS: 0.03536
Target RMS: 0.2
New RMS: 0.2
```

## How it works

1. Generate signal.
2. Scale to target RMS.
3. Verify.

## Concepts

RMS | Normalization | Loudness

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../48_phase_shift/README.md) · [Next ->](../50_aliasing_demo/README.md)

</div>
