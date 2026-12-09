<div align="center">

# Repeat an Audio Clip

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 12 of 50 - 🌱 Basic**

Loop a short clip several times.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../11_concatenate_audio/README.md) · [Next ->](../13_trim_silence/README.md)

</div>

---

## What it does

Looping repeats the same samples to create a longer signal. It is common in music production and test signal generation.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/12_repeat_audio
python repeat_audio.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Clip length: 3200
Repeats: 4
Looped length: 12800
Seconds: 0.8
Matches expected: True
```

## How it works

1. Create a short tone.
2. Repeat it with np.tile.
3. Verify total length equals repeats times clip length.

## Concepts

Looping | Tiling | Signals

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../11_concatenate_audio/README.md) · [Next ->](../13_trim_silence/README.md)

</div>
