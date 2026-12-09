""" Basic 20 - Change Playback Speed

Speed up audio by dropping samples (simple method).

Run:
    python change_speed.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
signal=(0.6*np.sin(2*np.pi*220*t)).astype(np.float32)
factor=1.5
idx=(np.arange(0,len(signal),factor)).astype(int)
fast=signal[idx[idx<len(signal)]].astype(np.float32)
print("Original length:", len(signal))
print("Fast length:", len(fast))
print("Original duration:", round(len(signal)/SR,3))
print("New duration (same SR):", round(len(fast)/SR,3))
print("Note: this simple method also raises pitch")
