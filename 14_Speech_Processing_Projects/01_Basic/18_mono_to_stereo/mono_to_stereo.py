""" Basic 18 - Convert Mono to Stereo

Duplicate a mono signal into left and right channels.

Run:
    python mono_to_stereo.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
mono=(0.4*np.sin(2*np.pi*330*t)).astype(np.float32)
stereo=np.stack([mono,mono], axis=1).astype(np.float32)
print("Mono shape:", mono.shape)
print("Stereo shape:", stereo.shape)
print("Channels identical:", bool(np.allclose(stereo[:,0], stereo[:,1])))
