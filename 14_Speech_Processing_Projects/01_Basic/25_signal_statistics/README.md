<div align="center">

# Signal Statistics Report

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 25 of 50 - 🌱 Basic**

Print a compact statistical summary of an audio signal.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../24_zero_crossing_rate/README.md) · [Next ->](../26_write_wav_file/README.md)

</div>

---

## What it does

Descriptive stats are a quick audio QA check before processing.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/25_signal_statistics
python signal_statistics.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
 samples: 16000
     min: -0.547753
     max: 0.575306
    mean: 0.000269
     std: 0.286664
     rms: 0.286665
    peak: 0.575306
```

## How it works

1. Generate noisy tone.
2. Compute min/max/mean/std/RMS.
3. Print report.

## Concepts

Statistics | Inspection | QA

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../24_zero_crossing_rate/README.md) · [Next ->](../26_write_wav_file/README.md)

</div>
