""" Basic 19 - Resample with Linear Interpolation

Change sample rate using simple linear interpolation.

Run:
    python resample_linear.py
"""
import numpy as np
SR=16000
signal=np.sin(2*np.pi*440*np.arange(SR)/SR).astype(np.float32)
def resample_linear(x, old_sr, new_sr):
    duration=len(x)/old_sr
    new_len=int(duration*new_sr)
    old_t=np.linspace(0,duration,len(x),endpoint=False)
    new_t=np.linspace(0,duration,new_len,endpoint=False)
    return np.interp(new_t, old_t, x).astype(np.float32)
out=resample_linear(signal,16000,8000)
print("Original sr/len:", 16000, len(signal))
print("New sr/len:", 8000, len(out))
print("Original RMS:", round(float(np.sqrt(np.mean(signal**2))),4))
print("New RMS:", round(float(np.sqrt(np.mean(out**2))),4))
