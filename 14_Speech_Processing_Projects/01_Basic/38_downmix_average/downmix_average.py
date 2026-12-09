""" Basic 38 - Downmix by Averaging

Average multiple channels/signals into one.

Run:
    python downmix_average.py
"""
import numpy as np
SR=16000; t=np.arange(SR)/SR
ch1=np.sin(2*np.pi*220*t); ch2=np.sin(2*np.pi*330*t); ch3=np.sin(2*np.pi*440*t)
mix=(ch1+ch2+ch3)/3
print('Channels:', 3)
print('Mix RMS:', round(float(np.sqrt(np.mean(mix**2))),4))
print('Mix peak:', round(float(np.max(np.abs(mix))),4))
