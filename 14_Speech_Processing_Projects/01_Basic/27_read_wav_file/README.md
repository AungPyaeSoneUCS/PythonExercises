<div align="center">

# Read a WAV File

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 27 of 50 - 🌱 Basic**

Write then read a WAV file and verify the samples round-trip.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../26_write_wav_file/README.md) · [Next ->](../28_wav_metadata/README.md)

</div>

---

## What it does

Reading WAV files is essential for offline speech pipelines.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/27_read_wav_file
python read_wav_file.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Channels: 1
Sample rate: 16000
Frames: 8000
Peak original: 0.5
Peak restored: 0.5
```

## How it works

1. Write a small WAV.
2. Read it back.
3. Compare frames and peak.

## Concepts

WAV | I/O | PCM

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../26_write_wav_file/README.md) · [Next ->](../28_wav_metadata/README.md)

</div>
