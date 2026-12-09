""" Intermediate 50 - Nearest Feature Match II

Classify a darker feature vector by nearest template.

Run:
    python nearest_feature_02.py
"""
import numpy as np
templates={"low":np.array([0.02,200.0]),"high":np.array([0.2,2000.0])}
query=np.array([0.03,1900.0])
d={k:float(np.linalg.norm(v-query)) for k,v in templates.items()}
print("Query:", query.tolist())
for k,v in d.items():
    print(k,"distance=",round(v,3))
print("Nearest:", min(d,key=d.get))
