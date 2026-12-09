""" Intermediate 47 - Energy VAD Threshold

Detect speech frames with an RMS threshold.

Run:
    python vad_threshold_01.py
"""
import numpy as np
SR=16000
rng=np.random.default_rng(0)
t=np.arange(SR//2)/SR
speech=0.6*np.sin(2*np.pi*220*t)
sig=np.concatenate([0.001*rng.standard_normal(SR//4),speech,0.001*rng.standard_normal(SR//4)]).astype(np.float32)
frame=400; hop=160
rms=np.array([float(np.sqrt(np.mean(sig[i:i+frame]**2))) for i in range(0,len(sig)-frame,hop)])
active=rms>0.02
print("Frames:", len(rms))
print("Active frames:", int(np.sum(active)))
print("Silent frames:", int(np.sum(~active)))
print("Speech ratio:", round(float(np.mean(active)),3))
