<div align="center">

# Pipeline Expert 05

![Level](https://img.shields.io/badge/Level-Expert-ef4444?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 5 of 50 - 🧪 Expert**

Run a pre-emphasis plus VAD pipeline on a 300 Hz signal.

[Speech Home](../../README.md) · [🧪 Expert index](../README.md) · [<- Prev](../04_pipeline_expert_04/README.md) · [Next ->](../06_pipeline_expert_06/README.md)

</div>

---

## What it does

Run a pre-emphasis plus VAD pipeline on a 300 Hz signal. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/04_Expert/05_pipeline_expert_05
python pipeline_expert_05.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Frames: 98
Active frames: 98
Mean RMS: 0.08125
Pipeline: pre-emphasis -> framing -> RMS VAD
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

Pre-emphasis | Framing | VAD

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🧪 Expert index](../README.md) · [<- Prev](../04_pipeline_expert_04/README.md) · [Next ->](../06_pipeline_expert_06/README.md)

</div>
