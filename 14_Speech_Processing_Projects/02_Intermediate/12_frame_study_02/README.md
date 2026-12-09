<div align="center">

# Frame Study 02

![Level](https://img.shields.io/badge/Level-Intermediate-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 12 of 50 - ⚙️ Intermediate**

Frame a signal with 220 sample windows.

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../11_frame_study_01/README.md) · [Next ->](../13_frame_study_03/README.md)

</div>

---

## What it does

Frame a signal with 220 sample windows. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/02_Intermediate/12_frame_study_02
python frame_study_02.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Frames: 176
Frame length: 220
Hop: 90
Mean frame RMS: 0.42425
Max frame RMS: 0.426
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

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../11_frame_study_01/README.md) · [Next ->](../13_frame_study_03/README.md)

</div>
