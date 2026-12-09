""" Basic 17 - Convert Stereo to Mono

Average two channels into a single mono signal.

Run:
    python stereo_to_mono.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
left=0.5*np.sin(2*np.pi*220*t); right=0.5*np.sin(2*np.pi*440*t)
stereo=np.stack([left,right], axis=1).astype(np.float32)
mono=np.mean(stereo,axis=1).astype(np.float32)
print("Stereo shape:", stereo.shape)
print("Mono shape:", mono.shape)
print("Left RMS:", round(float(np.sqrt(np.mean(left**2))),4))
print("Mono RMS:", round(float(np.sqrt(np.mean(mono**2))),4))
