""" Expert 46 - Speaker Expert 02

Identify a speaker from RMS and centroid variant 2.

Run:
    python speaker_expert_02.py
"""
import numpy as np
spk={"A":np.array([0.15,900.0]),"B":np.array([0.25,1800.0])}
obs=np.array([0.2,1400])
d={k:float(np.linalg.norm(v-obs)) for k,v in spk.items()}
print("Observation:", [round(float(x),4) for x in obs])
print("Distances:", {k:round(v,3) for k,v in d.items()})
print("Identified speaker:", min(d,key=d.get))
