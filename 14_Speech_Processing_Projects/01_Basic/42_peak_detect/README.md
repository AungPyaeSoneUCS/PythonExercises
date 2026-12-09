<div align="center">

# Detect Peaks in Waveform

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 42 of 50 - 🌱 Basic**

Find local maxima in a signal.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../41_simple_gate/README.md) · [Next ->](../43_rms_dbfs/README.md)

</div>

---

## What it does

Peak detection is used in onset and pitch analysis.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/42_peak_detect
python peak_detect.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Signal freq Hz: 50
Peaks found: 50
First 5 peak indices: [80, 400, 720, 1040, 1360]
```

## How it works

1. Generate signal.
2. Find local maxima.
3. Report peak count.

## Concepts

Peaks | Detection | Analysis

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../41_simple_gate/README.md) · [Next ->](../43_rms_dbfs/README.md)

</div>
