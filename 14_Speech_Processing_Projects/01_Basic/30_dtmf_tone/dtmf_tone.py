""" Basic 30 - Generate a DTMF Tone

Create a dual-tone like a phone keypad button.

Run:
    python dtmf_tone.py
"""
import numpy as np
SR=16000; DUR=0.5; f1,f2=770,1336
t=np.arange(int(SR*DUR))/SR
signal=(0.4*np.sin(2*np.pi*f1*t) + 0.4*np.sin(2*np.pi*f2*t)).astype(np.float32)
print("Key: 5")
print("Frequencies:", f1, f2)
print("Duration:", DUR)
print("Peak:", round(float(np.max(np.abs(signal))),4))
print("RMS:", round(float(np.sqrt(np.mean(signal**2))),4))
