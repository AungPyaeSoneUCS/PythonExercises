<div align="center">

# Change Playback Speed

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 20 of 50 - 🌱 Basic**

Speed up audio by dropping samples (simple method).

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../19_resample_linear/README.md) · [Next ->](../21_add_echo/README.md)

</div>

---

## What it does

Index-based speedup changes duration and also pitch, demonstrating the tempo/pitch trade-off.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/20_change_speed
python change_speed.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Original length: 16000
Fast length: 10667
Original duration: 1.0
New duration (same SR): 0.667
Note: this simple method also raises pitch
```

## How it works

1. Generate a tone.
2. Sample it with a step factor.
3. Report old/new duration.

## Concepts

Speed | Tempo | Pitch

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../19_resample_linear/README.md) · [Next ->](../21_add_echo/README.md)

</div>
