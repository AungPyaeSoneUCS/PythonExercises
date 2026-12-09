<div align="center">

# Concatenate Audio Segments

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 11 of 50 - 🌱 Basic**

Join multiple audio clips into one sequence.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../10_reverse_audio/README.md) · [Next ->](../12_repeat_audio/README.md)

</div>

---

## What it does

Concatenation places signals end to end. It is used for playlist building, dataset assembly and simple audio editing.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/11_concatenate_audio
python concatenate_audio.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Segment lengths: 3200 3200 3200
Total length: 9600
Total seconds: 0.6
Peak: 0.5
```

## How it works

1. Create three short tones.
2. Concatenate them with NumPy.
3. Report segment lengths and total length.

## Concepts

Concatenation | Editing | Arrays

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../10_reverse_audio/README.md) · [Next ->](../12_repeat_audio/README.md)

</div>
