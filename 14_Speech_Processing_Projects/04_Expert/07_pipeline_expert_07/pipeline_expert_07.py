""" Expert 07 - Pipeline Expert 07

Run a pre-emphasis plus VAD pipeline on a 360 Hz signal.

Run:
    python pipeline_expert_07.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
sig=(0.5*np.sin(2*np.pi*360*t)+0.05*np.random.default_rng(0).standard_normal(SR)).astype(np.float32)
pre=sig.copy(); pre[1:]=sig[1:]-0.97*sig[:-1]
frame=400; hop=160
rms=np.array([float(np.sqrt(np.mean(pre[i:i+frame]**2))) for i in range(0,len(pre)-frame,hop)])
active=rms>0.01
print("Frames:", len(rms))
print("Active frames:", int(np.sum(active)))
print("Mean RMS:", round(float(np.mean(rms)),5))
print("Pipeline: pre-emphasis -> framing -> RMS VAD")
