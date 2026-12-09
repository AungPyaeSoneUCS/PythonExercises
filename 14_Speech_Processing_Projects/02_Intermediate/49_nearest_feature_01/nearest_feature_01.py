""" Intermediate 49 - Nearest Feature Match

Classify a feature vector by nearest template.

Run:
    python nearest_feature_01.py
"""
import numpy as np
templates={"low":np.array([0.02,200.0]),"high":np.array([0.2,2000.0])}
query=np.array([0.18,900.0])
d={k:float(np.linalg.norm(v-query)) for k,v in templates.items()}
print("Query:", query.tolist())
for k,v in d.items():
    print(k,"distance=",round(v,3))
print("Nearest:", min(d,key=d.get))
