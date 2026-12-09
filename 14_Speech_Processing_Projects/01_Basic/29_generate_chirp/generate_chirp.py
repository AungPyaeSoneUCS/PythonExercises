""" Basic 29 - Generate a Chirp Signal

Sweep frequency from low to high over time.

Run:
    python generate_chirp.py
"""
import numpy as np
SR=16000; DUR=1.0; f0,f1=200,2000
t=np.arange(int(SR*DUR))/SR
phase=2*np.pi*(f0*t + (f1-f0)/(2*DUR)*t*t)
signal=(0.7*np.sin(phase)).astype(np.float32)
print("Start freq Hz:", f0)
print("End freq Hz:", f1)
print("Duration s:", DUR)
print("Samples:", len(signal))
print("RMS:", round(float(np.sqrt(np.mean(signal**2))),4))
