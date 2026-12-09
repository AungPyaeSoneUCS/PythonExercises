""" Advanced 45 - HMM Advanced 01

Decode silence/speech states with Viterbi variant 1.

Run:
    python hmm_advanced_01.py
"""
import numpy as np
states=["silence","speech"]
trans=np.array([[0.8,0.2],[0.2,0.8]])
emit=np.array([[0.9,0.1],[0.1,0.9]])
obs=[0,0,1,1,1,0]
T=len(obs); N=2
V=np.zeros((T,N)); path=np.zeros((T,N),dtype=int)
V[0]=np.array([0.6,0.4])*emit[obs[0]]
for t in range(1,T):
    for s in range(N):
        seq=V[t-1]*trans[:,s]
        path[t,s]=int(np.argmax(seq))
        V[t,s]=emit[obs[t],s]*np.max(seq)
best=[0]*T; best[-1]=int(np.argmax(V[-1]))
for t in range(T-2,-1,-1):
    best[t]=path[t+1,best[t+1]]
print("Observations:", obs)
print("Decoded:", [states[i] for i in best])
