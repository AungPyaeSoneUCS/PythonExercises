<div align="center">

# Tone and Silence Pattern

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 47 of 50 - 🌱 Basic**

Create a patterned tone/silence sequence.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../46_audio_segment_energy/README.md) · [Next ->](../48_phase_shift/README.md)

</div>

---

## What it does

Patterns like this are useful for testing VAD and segmentation.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/47_tone_and_silence_pattern
python tone_and_silence_pattern.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Total duration s: 1.0
Nonzero ratio: 0.697
Blocks: tone0.2, sil0.1, tone0.3, sil0.2, tone0.2
```

## How it works

1. Build tone and silence blocks.
2. Concatenate pattern.
3. Report block durations.

## Concepts

Pattern | VAD | Segmentation

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../46_audio_segment_energy/README.md) · [Next ->](../48_phase_shift/README.md)

</div>
