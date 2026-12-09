<div align="center">

# Apply a Fade In

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 15 of 50 - 🌱 Basic**

Gradually ramp the signal from silence to full volume.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../14_split_audio_chunks/README.md) · [Next ->](../16_fade_out/README.md)

</div>

---

## What it does

A fade-in avoids an abrupt click at the start of audio. It multiplies the beginning of the signal by a ramp from 0 to 1.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/15_fade_in
python fade_in.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Fade samples: 3200
Start RMS: 0.0715
End RMS: 0.495
Peak: 0.7
```

## How it works

1. Generate a tone.
2. Create a linear ramp for the first N samples.
3. Multiply and report start/end RMS.

## Concepts

Fade | Envelope | Clicks

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../14_split_audio_chunks/README.md) · [Next ->](../16_fade_out/README.md)

</div>
