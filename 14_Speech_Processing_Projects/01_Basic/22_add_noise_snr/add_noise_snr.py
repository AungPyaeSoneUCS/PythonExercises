""" Basic 22 - Add Noise at Target SNR

Mix Gaussian noise into a clean tone at a chosen SNR.

Run:
    python add_noise_snr.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
clean=(0.6*np.sin(2*np.pi*440*t)).astype(np.float32)
rng=np.random.default_rng(2)
noise=rng.normal(0,1,len(clean)).astype(np.float32)
snr_db=10
scale=np.sqrt(np.mean(clean**2)/(np.mean(noise**2)*(10**(snr_db/10))))
noisy=clean + noise*scale
actual_snr=10*np.log10(np.mean(clean**2)/np.mean((noisy-clean)**2))
print("Target SNR dB:", snr_db)
print("Actual SNR dB:", round(float(actual_snr),2))
print("Clean RMS:", round(float(np.sqrt(np.mean(clean**2))),4))
print("Noisy RMS:", round(float(np.sqrt(np.mean(noisy**2))),4))
