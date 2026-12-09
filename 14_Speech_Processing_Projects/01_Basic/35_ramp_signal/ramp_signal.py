""" Basic 35 - Generate a Ramp Signal

Create a linearly increasing signal.

Run:
    python ramp_signal.py
"""
import numpy as np
sig=np.linspace(-1,1,16000).astype(np.float32)
print('Length:', len(sig))
print('Min/Max:', round(float(sig.min()),3), round(float(sig.max()),3))
print('Mean:', round(float(sig.mean()),6))
print('First/last:', round(float(sig[0]),3), round(float(sig[-1]),3))
