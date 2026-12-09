<div align="center">

# Convert Mono to Stereo

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 18 of 50 - 🌱 Basic**

Duplicate a mono signal into left and right channels.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../17_stereo_to_mono/README.md) · [Next ->](../19_resample_linear/README.md)

</div>

---

## What it does

Duplicating mono into two channels satisfies stereo-only APIs without changing content.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/18_mono_to_stereo
python mono_to_stereo.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Mono shape: (16000,)
Stereo shape: (16000, 2)
Channels identical: True
```

## How it works

1. Generate mono tone.
2. Stack into two channels.
3. Verify channels match.

## Concepts

Mono | Stereo | Channels

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../17_stereo_to_mono/README.md) · [Next ->](../19_resample_linear/README.md)

</div>
