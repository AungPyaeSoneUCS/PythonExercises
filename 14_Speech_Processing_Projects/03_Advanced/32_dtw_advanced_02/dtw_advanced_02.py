""" Advanced 32 - DTW Advanced 02

Align speech-like sequences of length 12.

Run:
    python dtw_advanced_02.py
"""
import numpy as np
a=np.arange(12)
b=np.concatenate([a[:12//2],a[12//2:]+1])
n,m=len(a),len(b)
D=np.full((n+1,m+1), np.inf); D[0,0]=0
for i in range(1,n+1):
    for j in range(1,m+1):
        D[i,j]=abs(a[i-1]-b[j-1])+min(D[i-1,j],D[i,j-1],D[i-1,j-1])
print("Sequence A length:", n)
print("Sequence B length:", m)
print("DTW distance:", round(float(D[n,m]),3))
