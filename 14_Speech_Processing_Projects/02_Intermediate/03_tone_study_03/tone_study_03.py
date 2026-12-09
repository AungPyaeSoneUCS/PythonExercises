""" Intermediate 03 - Tone Study 03

Study a 205 Hz tone in the time domain.

Run:
    python tone_study_03.py
"""
import numpy as np
SR=16000; DUR=0.4; FREQ=205
t=np.arange(int(SR*DUR))/SR
sig=(0.6*np.sin(2*np.pi*FREQ*t)).astype(np.float32)
print("Frequency Hz:", FREQ)
print("Duration s:", round(len(sig)/SR,3))
print("RMS:", round(float(np.sqrt(np.mean(sig**2))),5))
print("Peak:", round(float(np.max(np.abs(sig))),5))
