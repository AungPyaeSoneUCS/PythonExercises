<div align="center">

# DTW Advanced 09

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 39 of 50 - 🚀 Advanced**

Align speech-like sequences of length 26.

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../38_dtw_advanced_08/README.md) · [Next ->](../40_dtw_advanced_10/README.md)

</div>

---

## What it does

Align speech-like sequences of length 26. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/03_Advanced/39_dtw_advanced_09
python dtw_advanced_09.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Sequence A length: 26
Sequence B length: 26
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

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../38_dtw_advanced_08/README.md) · [Next ->](../40_dtw_advanced_10/README.md)

</div>
