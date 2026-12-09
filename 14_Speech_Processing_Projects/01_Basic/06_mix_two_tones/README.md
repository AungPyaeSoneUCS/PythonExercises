<div align="center">

# Mix Two Tones

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 6 of 50 - 🌱 Basic**

Combine two sine waves into one signal.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../05_generate_silence/README.md) · [Next ->](../07_amplitude_scale/README.md)

</div>

---

## What it does

Mixing adds signals sample by sample. Here we blend 440 Hz and 660 Hz tones to create a simple chord-like sound.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/06_mix_two_tones
python mix_two_tones.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Tone A: 440 Hz RMS 0.4243
Tone B: 660 Hz RMS 0.4243
Mixed RMS: 0.3
Mixed peak: 0.5718
Length: 16000
```

## How it works

1. Generate two sine waves of equal length.
2. Average them to avoid clipping.
3. Report individual and mixed RMS values.

## Concepts

Mixing | Superposition | RMS

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../05_generate_silence/README.md) · [Next ->](../07_amplitude_scale/README.md)

</div>
