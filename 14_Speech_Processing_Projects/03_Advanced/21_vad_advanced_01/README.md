<div align="center">

# VAD Advanced 01

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 21 of 50 - 🚀 Advanced**

Run energy VAD on a 205 Hz speech segment.

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../20_pitch_advanced_10/README.md) · [Next ->](../22_vad_advanced_02/README.md)

</div>

---

## What it does

Run energy VAD on a 205 Hz speech segment. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/03_Advanced/21_vad_advanced_01
python vad_advanced_01.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Frames: 98
Active frames: 52
Silent frames: 46
Speech ratio: 0.531
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

VAD | Energy | Segmentation

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../20_pitch_advanced_10/README.md) · [Next ->](../22_vad_advanced_02/README.md)

</div>
