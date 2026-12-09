""" Basic 47 - Tone and Silence Pattern

Create a patterned tone/silence sequence.

Run:
    python tone_and_silence_pattern.py
"""
import numpy as np
SR=16000
tone=lambda d:0.6*np.sin(2*np.pi*440*np.arange(int(SR*d))/SR)
sil=lambda d:np.zeros(int(SR*d))
sig=np.concatenate([tone(0.2),sil(0.1),tone(0.3),sil(0.2),tone(0.2)]).astype(np.float32)
print('Total duration s:', round(len(sig)/SR,3))
print('Nonzero ratio:', round(float(np.sum(np.abs(sig)>0.001))/len(sig),3))
print('Blocks: tone0.2, sil0.1, tone0.3, sil0.2, tone0.2')
