""" Basic 24 - Compute Zero Crossing Rate

Count how often a waveform crosses zero.

Run:
    python zero_crossing_rate.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
tone=0.8*np.sin(2*np.pi*200*t)
rng=np.random.default_rng(0)
noise=rng.uniform(-1,1,SR)
def zcr(x): return float(np.mean(np.abs(np.diff(np.signbit(x)))))
print("Tone ZCR:", round(zcr(tone),5))
print("Noise ZCR:", round(zcr(noise),5))
print("Noise has higher ZCR:", zcr(noise)>zcr(tone))
