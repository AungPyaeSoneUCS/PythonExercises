""" Intermediate 14 - Frame Study 04

Frame a signal with 240 sample windows.

Run:
    python frame_study_04.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
sig=(0.6*np.sin(2*np.pi*260*t)).astype(np.float32)
frame=240; hop=100
frames=np.array([sig[i:i+frame] for i in range(0,len(sig)-frame,hop)])
rms=np.sqrt(np.mean(frames**2,axis=1))
print("Frames:", frames.shape[0])
print("Frame length:", frame)
print("Hop:", hop)
print("Mean frame RMS:", round(float(np.mean(rms)),5))
print("Max frame RMS:", round(float(np.max(rms)),5))
