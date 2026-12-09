""" Basic 49 - Normalize to Target RMS

Scale signal to a target RMS level.

Run:
    python normalize_rms.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
sig=0.05*np.sin(2*np.pi*440*t)
target=0.2
out=sig*(target/(float(np.sqrt(np.mean(sig**2)))+1e-9))
print('Original RMS:', round(float(np.sqrt(np.mean(sig**2))),5))
print('Target RMS:', target)
print('New RMS:', round(float(np.sqrt(np.mean(out**2))),5))
