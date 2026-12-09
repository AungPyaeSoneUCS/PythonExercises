""" Basic 01 - Generate a Sine Wave

Create a pure 440 Hz tone and report its basic properties.

Run:
    python generate_sine_wave.py
"""
import numpy as np
SR=16000; DUR=1.0; FREQ=440.0
def main():
    t=np.arange(int(SR*DUR))/SR
    signal=(0.8*np.sin(2*np.pi*FREQ*t)).astype(np.float32)
    print("Sample rate:", SR)
    print("Duration (s):", round(len(signal)/SR,3))
    print("Frequency (Hz):", FREQ)
    print("Samples:", len(signal))
    print("Peak amplitude:", round(float(np.max(np.abs(signal))),4))
    print("RMS:", round(float(np.sqrt(np.mean(signal**2))),4))
    print("First 8 samples:", [round(float(x),5) for x in signal[:8]])
if __name__ == "__main__":
    main()
