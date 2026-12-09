""" Basic 07 - Scale Amplitude

Change signal loudness by multiplying samples.

Run:
    python amplitude_scale.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
signal=0.2*np.sin(2*np.pi*440*t)
def main():
    gained=(signal*2.5).astype(np.float32)
    print("Original peak:", round(float(np.max(np.abs(signal))),4))
    print("Gained peak:", round(float(np.max(np.abs(gained))),4))
    print("Original RMS:", round(float(np.sqrt(np.mean(signal**2))),4))
    print("Gained RMS:", round(float(np.sqrt(np.mean(gained**2))),4))
    print("Gain factor:", 2.5)
if __name__ == "__main__":
    main()
