""" Intermediate 24 - Window Study 04

Apply a hamming window to a speech frame.

Run:
    python window_study_04.py
"""
import numpy as np
N=300
win=np.hamming(N).astype(np.float32)
frame=np.ones(N,dtype=np.float32)
out=frame*win
print("Window length:", N)
print("Min/Max:", round(float(win.min()),6), round(float(win.max()),4))
print("Edge values:", round(float(win[0]),6), round(float(win[-1]),6))
print("Energy ratio:", round(float(np.sum(out**2)/np.sum(frame**2)),4))
