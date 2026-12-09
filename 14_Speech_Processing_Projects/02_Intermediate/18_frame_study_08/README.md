<div align="center">

# Frame Study 08

![Level](https://img.shields.io/badge/Level-Intermediate-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 18 of 50 - ⚙️ Intermediate**

Frame a signal with 280 sample windows.

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../17_frame_study_07/README.md) · [Next ->](../19_frame_study_09/README.md)

</div>

---

## What it does

Frame a signal with 280 sample windows. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/02_Intermediate/18_frame_study_08
python frame_study_08.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Frames: 131
Frame length: 280
Hop: 120
Mean frame RMS: 0.42427
Max frame RMS: 0.42599
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

Framing | Overlap | RMS

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../17_frame_study_07/README.md) · [Next ->](../19_frame_study_09/README.md)

</div>
