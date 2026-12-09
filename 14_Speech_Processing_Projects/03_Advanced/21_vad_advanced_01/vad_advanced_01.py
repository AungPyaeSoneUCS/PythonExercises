""" Advanced 21 - VAD Advanced 01

Run energy VAD on a 205 Hz speech segment.

Run:
    python vad_advanced_01.py
"""
import numpy as np
SR=16000
rng=np.random.default_rng(0)
t=np.arange(SR//2)/SR
speech=0.6*np.sin(2*np.pi*205*t)
sig=np.concatenate([0.001*rng.standard_normal(SR//4),speech,0.001*rng.standard_normal(SR//4)]).astype(np.float32)
frame=400; hop=160
rms=np.array([float(np.sqrt(np.mean(sig[i:i+frame]**2))) for i in range(0,len(sig)-frame,hop)])
active=rms>0.015
print("Frames:", len(rms))
print("Active frames:", int(np.sum(active)))
print("Silent frames:", int(np.sum(~active)))
print("Speech ratio:", round(float(np.mean(active)),3))
