""" Expert 44 - Keyword Expert 04

Spot a keyword with template matching variant 4.

Run:
    python keyword_expert_04.py
"""
import numpy as np
templates={"yes":np.array([0.2,0.02,800.0]),"no":np.array([0.1,0.3,1500.0])}
query=np.array([0.22999999999999998,0.22,1500])
d={k:float(np.linalg.norm(v-query)) for k,v in templates.items()}
guess=min(d,key=d.get)
print("Query:", [round(float(x),4) for x in query])
for k,v in d.items():
    print(k,"dist=",round(v,3))
print("Detected:", guess)
