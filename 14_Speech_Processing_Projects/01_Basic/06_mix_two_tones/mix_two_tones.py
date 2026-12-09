""" Basic 06 - Mix Two Tones

Combine two sine waves into one signal.

Run:
    python mix_two_tones.py
"""
import numpy as np
SR=16000; DUR=1.0
def tone(freq, amp=0.6):
    t=np.arange(int(SR*DUR))/SR
    return amp*np.sin(2*np.pi*freq*t)
def main():
    a=tone(440); b=tone(660)
    mixed=((a+b)/2).astype(np.float32)
    print("Tone A: 440 Hz RMS", round(float(np.sqrt(np.mean(a**2))),4))
    print("Tone B: 660 Hz RMS", round(float(np.sqrt(np.mean(b**2))),4))
    print("Mixed RMS:", round(float(np.sqrt(np.mean(mixed**2))),4))
    print("Mixed peak:", round(float(np.max(np.abs(mixed))),4))
    print("Length:", len(mixed))
if __name__ == "__main__":
    main()
