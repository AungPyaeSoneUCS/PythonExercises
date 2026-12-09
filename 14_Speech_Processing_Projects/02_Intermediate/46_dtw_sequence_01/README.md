<div align="center">

# DTW Sequence Alignment

![Level](https://img.shields.io/badge/Level-Intermediate-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 46 of 50 - ⚙️ Intermediate**

Align two similar sequences with dynamic time warping.

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../45_fft_study_05/README.md) · [Next ->](../47_vad_threshold_01/README.md)

</div>

---

## What it does

Align two similar sequences with dynamic time warping. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/02_Intermediate/46_dtw_sequence_01
python dtw_sequence_01.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Sequence A length: 12
Sequence B length: 12
DTW distance: 2.0
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

DTW | Sequence alignment | Distance

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../45_fft_study_05/README.md) · [Next ->](../47_vad_threshold_01/README.md)

</div>
