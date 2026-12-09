""" Basic 45 - Int16 PCM Roundtrip

Convert float audio to int16 and back.

Run:
    python int16_pcm_roundtrip.py
"""
import numpy as np
t=np.arange(16000)/16000
sig=0.7*np.sin(2*np.pi*440*t)
pcm16=(np.clip(sig,-1,1)*32767).astype(np.int16)
back=pcm16.astype(np.float32)/32767
err=np.max(np.abs(sig-back))
print('Max roundtrip error:', round(float(err),6))
print('SNR dB approx:', round(20*np.log10((np.sqrt(np.mean(sig**2))+1e-9)/(np.sqrt(np.mean((sig-back)**2))+1e-12)),2))
