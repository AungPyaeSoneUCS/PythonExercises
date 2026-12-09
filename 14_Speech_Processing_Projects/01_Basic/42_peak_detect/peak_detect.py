""" Basic 42 - Detect Peaks in Waveform

Find local maxima in a signal.

Run:
    python peak_detect.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
sig=np.sin(2*np.pi*50*t)
peaks=[i for i in range(1,len(sig)-1) if sig[i-1] < sig[i] and sig[i] > sig[i+1]]
print('Signal freq Hz: 50')
print('Peaks found:', len(peaks))
print('First 5 peak indices:', peaks[:5])
