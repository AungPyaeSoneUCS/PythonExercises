""" Expert 29 - Vocoder Expert 09

Synthesize voiced speech with 280 Hz pitch.

Run:
    python vocoder_expert_09.py
"""
import numpy as np
SR=16000
f0=280; dur=0.5
t=np.arange(int(SR*dur))/SR
pulse=np.zeros(len(t))
period=max(1,int(SR/f0))
pulse[::period]=1.0
k=np.exp(-np.arange(80)/20)*np.sin(2*np.pi*700*np.arange(80)/SR)
out=np.convolve(pulse,k,mode='same')
print("F0 Hz:", f0)
print("Period samples:", period)
print("Output RMS:", round(float(np.sqrt(np.mean(out**2))),5))
