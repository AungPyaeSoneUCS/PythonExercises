""" Basic 37 - Simulate Bit Depths

Compare 16-bit and 4-bit quantization.

Run:
    python bit_depth_simulation.py
"""
import numpy as np
t=np.arange(16000)/16000
sig=0.8*np.sin(2*np.pi*440*t)
def q(x,bits):
    levels=2**bits; v=np.round((np.clip(x,-1,1)+1)/2*(levels-1)); return v/(levels-1)*2-1
q16=q(sig,16); q4=q(sig,4)
print('16-bit error RMS:', round(float(np.sqrt(np.mean((sig-q16)**2))),7))
print('4-bit error RMS:', round(float(np.sqrt(np.mean((sig-q4)**2))),5))
print('4-bit levels:', 2**4)
