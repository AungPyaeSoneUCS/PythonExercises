<div align="center">

# Generate a Pulse Train

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 36 of 50 - 🌱 Basic**

Create periodic pulses.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../35_ramp_signal/README.md) · [Next ->](../37_bit_depth_simulation/README.md)

</div>

---

## What it does

Pulse trains model excitations in simple speech synthesis.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/36_pulse_train
python pulse_train.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Period samples: 160
Pulse width: 10
Duty cycle: 0.0625
Pulses: 100
```

## How it works

1. Set period and width.
2. Generate pulses.
3. Report duty cycle.

## Concepts

Pulse train | Excitation | Periodic

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../35_ramp_signal/README.md) · [Next ->](../37_bit_depth_simulation/README.md)

</div>
