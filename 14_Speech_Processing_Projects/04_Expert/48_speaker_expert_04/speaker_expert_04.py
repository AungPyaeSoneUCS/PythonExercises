""" Expert 48 - Speaker Expert 04

Identify a speaker from RMS and centroid variant 4.

Run:
    python speaker_expert_04.py
"""
import numpy as np
spk={"A":np.array([0.15,900.0]),"B":np.array([0.25,1800.0])}
obs=np.array([0.28,2000])
d={k:float(np.linalg.norm(v-obs)) for k,v in spk.items()}
print("Observation:", [round(float(x),4) for x in obs])
print("Distances:", {k:round(v,3) for k,v in d.items()})
print("Identified speaker:", min(d,key=d.get))
