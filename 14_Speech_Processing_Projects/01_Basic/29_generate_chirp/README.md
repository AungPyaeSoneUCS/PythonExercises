<div align="center">

# Generate a Chirp Signal

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 29 of 50 - 🌱 Basic**

Sweep frequency from low to high over time.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../28_wav_metadata/README.md) · [Next ->](../30_dtmf_tone/README.md)

</div>

---

## What it does

A chirp tests systems across frequencies with a linearly changing instantaneous frequency.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/29_generate_chirp
python generate_chirp.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Start freq Hz: 200
End freq Hz: 2000
Duration s: 1.0
Samples: 16000
RMS: 0.495
```

## How it works

1. Define start/end frequencies.
2. Compute phase.
3. Report sweep stats.

## Concepts

Chirp | Sweep | Frequency

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../28_wav_metadata/README.md) · [Next ->](../30_dtmf_tone/README.md)

</div>
