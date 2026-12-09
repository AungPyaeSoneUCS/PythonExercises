<div align="center">

# Trim Leading and Trailing Silence

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 13 of 50 - 🌱 Basic**

Remove quiet samples from the start and end of a signal.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../12_repeat_audio/README.md) · [Next ->](../14_split_audio_chunks/README.md)

</div>

---

## What it does

Silence trimming is a basic preprocessing step in speech datasets. A simple amplitude threshold decides what counts as silence.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/13_trim_silence
python trim_silence.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Original length: 9800
Trimmed length: 4799
Removed samples: 5001
Trimmed peak: 0.5
```

## How it works

1. Pad a tone with silence on both ends.
2. Find the first and last samples above a threshold.
3. Return the trimmed signal.

## Concepts

Trimming | Thresholds | Preprocessing

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../12_repeat_audio/README.md) · [Next ->](../14_split_audio_chunks/README.md)

</div>
