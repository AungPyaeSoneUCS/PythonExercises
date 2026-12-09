<div align="center">

# Convert Stereo to Mono

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 17 of 50 - 🌱 Basic**

Average two channels into a single mono signal.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../16_fade_out/README.md) · [Next ->](../18_mono_to_stereo/README.md)

</div>

---

## What it does

Mono conversion averages left and right channels so speech pipelines get one channel.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/17_stereo_to_mono
python stereo_to_mono.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Stereo shape: (16000, 2)
Mono shape: (16000,)
Left RMS: 0.3536
Mono RMS: 0.25
```

## How it works

1. Create stereo tones.
2. Average channels.
3. Report shapes and RMS.

## Concepts

Stereo | Mono | Channels

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../16_fade_out/README.md) · [Next ->](../18_mono_to_stereo/README.md)

</div>
