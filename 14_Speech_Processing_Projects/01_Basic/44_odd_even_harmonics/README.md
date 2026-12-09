<div align="center">

# Odd vs Even Harmonics

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 44 of 50 - 🌱 Basic**

Build signals from odd or even harmonics.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../43_rms_dbfs/README.md) · [Next ->](../45_int16_pcm_roundtrip/README.md)

</div>

---

## What it does

Harmonic composition shapes timbre (clarinet-like vs brass-like).

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/44_odd_even_harmonics
python odd_even_harmonics.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Odd harmonic top bins Hz: [219, 223, 660, 215]
Even harmonic top bins Hz: [441, 438, 879, 1320]
```

## How it works

1. Synthesize odd-harmonic and even-harmonic signals.
2. Compare spectra peaks.

## Concepts

Harmonics | Timbre | Synthesis

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../43_rms_dbfs/README.md) · [Next ->](../45_int16_pcm_roundtrip/README.md)

</div>
