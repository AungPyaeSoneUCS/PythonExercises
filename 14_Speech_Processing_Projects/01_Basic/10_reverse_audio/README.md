<div align="center">

# Reverse Audio

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 10 of 50 - 🌱 Basic**

Play samples in reverse order.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../09_clip_signal/README.md) · [Next ->](../11_concatenate_audio/README.md)

</div>

---

## What it does

Reversing audio flips the signal in time. It preserves the sample values but completely changes perception.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/10_reverse_audio
python reverse_audio.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Length: 8000
First 5 original: [0.0, 0.0471, 0.0939, 0.1401, 0.1855]
First 5 reversed: [-0.1401, -0.2724, -0.3896, -0.4854, -0.5543]
Last original == first reversed: True
```

## How it works

1. Generate a short chirp-like signal.
2. Reverse it with slicing.
3. Show first and last samples before/after.

## Concepts

Time reversal | Indexing | Signals

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../09_clip_signal/README.md) · [Next ->](../11_concatenate_audio/README.md)

</div>
