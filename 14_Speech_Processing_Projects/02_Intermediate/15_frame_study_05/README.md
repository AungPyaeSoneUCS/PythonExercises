<div align="center">

# Frame Study 05

![Level](https://img.shields.io/badge/Level-Intermediate-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 15 of 50 - ⚙️ Intermediate**

Frame a signal with 250 sample windows.

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../14_frame_study_04/README.md) · [Next ->](../16_frame_study_06/README.md)

</div>

---

## What it does

Frame a signal with 250 sample windows. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/02_Intermediate/15_frame_study_05
python frame_study_05.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Frames: 150
Frame length: 250
Hop: 105
Mean frame RMS: 0.42423
Max frame RMS: 0.42969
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

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../14_frame_study_04/README.md) · [Next ->](../16_frame_study_06/README.md)

</div>
