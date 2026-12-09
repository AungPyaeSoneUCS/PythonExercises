""" Advanced 43 - GMM Advanced 03

Score energy observations with a 2-component GMM variant 3.

Run:
    python gmm_advanced_03.py
"""
import numpy as np
means=np.array([0.01,0.2]); vars=np.array([0.005**2,0.05**2])
obs=[0.008,0.012,0.18,0.25]
for x in obs:
    scores=[-0.5*np.log(2*np.pi*v)-((x-m)**2)/(2*v) for m,v in zip(means,vars)]
    print("x",x,"-> comp",int(np.argmax(scores)))
