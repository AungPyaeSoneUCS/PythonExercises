""" Basic 33 - Rectify a Signal

Take absolute value of waveform samples.

Run:
    python rectify_signal.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
sig=np.sin(2*np.pi*220*t)
rect=np.abs(sig)
print('Mean before:', round(float(np.mean(sig)),6))
print('Mean after rectification:', round(float(np.mean(rect)),4))
print('Peak after:', round(float(np.max(rect)),4))
