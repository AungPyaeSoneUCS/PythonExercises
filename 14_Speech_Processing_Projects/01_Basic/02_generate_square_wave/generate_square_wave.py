""" Basic 02 - Generate a Square Wave

Synthesise a square wave and measure its harmonic-rich shape.

Run:
    python generate_square_wave.py
"""
import numpy as np
SR=16000; FREQ=220.0; DUR=0.5
def main():
    t=np.arange(int(SR*DUR))/SR
    signal=0.8*np.sign(np.sin(2*np.pi*FREQ*t)).astype(np.float32)
    zc=int(np.sum(np.abs(np.diff(signal>0))))
    print("Frequency (Hz):", FREQ)
    print("Samples:", len(signal))
    print("Unique levels:", np.unique(signal).tolist())
    print("Zero crossings:", zc)
    print("RMS:", round(float(np.sqrt(np.mean(signal**2))),4))
if __name__ == "__main__":
    main()
