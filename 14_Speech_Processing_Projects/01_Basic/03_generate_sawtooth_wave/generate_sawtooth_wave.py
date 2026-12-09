""" Basic 03 - Generate a Sawtooth Wave

Build a sawtooth waveform from a phase ramp.

Run:
    python generate_sawtooth_wave.py
"""
import numpy as np
SR=16000; FREQ=220.0; DUR=0.5
def main():
    t=np.arange(int(SR*DUR))/SR
    phase=(t*FREQ)%1.0
    signal=((2*phase-1)*0.8).astype(np.float32)
    print("Frequency (Hz):", FREQ)
    print("Min/Max:", round(float(signal.min()),4), round(float(signal.max()),4))
    print("Mean:", round(float(signal.mean()),6))
    print("First 10 samples:", [round(float(x),4) for x in signal[:10]])
if __name__ == "__main__":
    main()
