""" Basic 39 - Pad or Trim to Length

Make a signal exactly a target length.

Run:
    python signal_pad_trim.py
"""
import numpy as np
sig=np.ones(1200,dtype=np.float32)*0.5
target=1600
padded=np.pad(sig,(0,max(0,target-len(sig))))[:target]
trimmed=sig[:800]
print('Original:', len(sig))
print('Padded to target:', len(padded))
print('Trimmed to 800:', len(trimmed))
