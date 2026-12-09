<div align="center">

# RMS in dBFS

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 43 of 50 - 🌱 Basic**

Convert RMS level to dBFS.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../42_peak_detect/README.md) · [Next ->](../44_odd_even_harmonics/README.md)

</div>

---

## What it does

dBFS is a common digital audio level unit.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/43_rms_dbfs
python rms_dbfs.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Quiet dBFS: -43.01
Loud dBFS: -9.03
Difference dB: 33.98
```

## How it works

1. Generate signals.
2. Compute RMS and dBFS.
3. Compare levels.

## Concepts

dBFS | RMS | Level

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../42_peak_detect/README.md) · [Next ->](../44_odd_even_harmonics/README.md)

</div>
