<div align="center">

# Window Study 06

![Level](https://img.shields.io/badge/Level-Intermediate-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 26 of 50 - ⚙️ Intermediate**

Apply a blackman window to a speech frame.

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../25_window_study_05/README.md) · [Next ->](../27_window_study_07/README.md)

</div>

---

## What it does

Apply a blackman window to a speech frame. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/02_Intermediate/26_window_study_06
python window_study_06.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Window length: 350
Min/Max: -0.0 1.0
Edge values: -0.0 -0.0
Energy ratio: 0.3037
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

Windowing | Taper | FFT prep

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [⚙️ Intermediate index](../README.md) · [<- Prev](../25_window_study_05/README.md) · [Next ->](../27_window_study_07/README.md)

</div>
