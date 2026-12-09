""" Advanced 04 - Mel Advanced 04

Compute 24 log-Mel bands for speech features.

Run:
    python mel_advanced_04.py
"""
import numpy as np
SR=16000
mag=np.ones(257)
n_mels=24
bins=np.array_split(np.arange(len(mag)), n_mels)
energies=np.array([mag[b].sum() for b in bins])
logmel=np.log(energies+1e-9)
print("FFT bins:", len(mag))
print("Mel bands:", n_mels)
print("Log-mel first 5:", [round(float(x),3) for x in logmel[:5]])
print("Log-mel range:", round(float(logmel.min()),3), round(float(logmel.max()),3))
