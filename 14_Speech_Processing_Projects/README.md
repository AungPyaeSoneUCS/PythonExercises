<div align="center">

# 🎙️ Speech Processing Projects

![Projects](https://img.shields.io/badge/Projects-200-111827?style=for-the-badge)
![Levels](https://img.shields.io/badge/Levels-4-6366f1?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Core-NumPy%20%2B%20stdlib-6b7280?style=for-the-badge)

**200 runnable speech-processing projects — 50 Basic, 50 Intermediate, 50 Advanced and 50 Expert.**

Every folder contains a single Python script and its own README. Every project runs
headlessly, uses synthetic audio, and needs no downloads, no microphone and no API keys.

[🌱 Basic](01_Basic/README.md) · [⚙️ Intermediate](02_Intermediate/README.md) · [🚀 Advanced](03_Advanced/README.md) · [🧪 Expert](04_Expert/README.md) · [🏠 Home](../README.md)

</div>

---

## Why this collection

- **Self-contained** — one folder = one runnable script + README.
- **Progressive** — start with waveforms and WAV files, finish with mini speech systems.
- **Dependency-light** — NumPy plus the Python standard library. No hidden audio stack.
- **Learn by running** — each README includes real output captured from a real run.
- **Synthetic and safe** — signals are generated in code, so tests are reproducible.

## Layout

```text
14_Speech_Processing_Projects/
├── 01_Basic/          50 waveform and audio-I/O fundamentals
├── 02_Intermediate/   50 framing, windowing, spectra and filters
├── 03_Advanced/       50 features, models and classic algorithms
└── 04_Expert/         50 end-to-end mini speech systems
```

## Run any project

```powershell
cd 14_Speech_Processing_Projects/01_Basic/01_generate_sine_wave
python generate_sine_wave.py
```

Each level folder has its own index README, and every project README links back here
and to the previous and next project.

---

## Complete catalogue

### 🌱 Basic — 50 projects

[Open the Basic level index](01_Basic/README.md)

| # | Project | What you build |
|---:|---|---|
| 01 | [Generate a Sine Wave](01_Basic/01_generate_sine_wave/README.md) | Create a pure 440 Hz tone and report its basic properties. |
| 02 | [Generate a Square Wave](01_Basic/02_generate_square_wave/README.md) | Synthesise a square wave and measure its harmonic-rich shape. |
| 03 | [Generate a Sawtooth Wave](01_Basic/03_generate_sawtooth_wave/README.md) | Build a sawtooth waveform from a phase ramp. |
| 04 | [Generate White Noise](01_Basic/04_generate_white_noise/README.md) | Create random noise with a flat distribution. |
| 05 | [Generate Silence](01_Basic/05_generate_silence/README.md) | Create a silent buffer and verify it contains only zeros. |
| 06 | [Mix Two Tones](01_Basic/06_mix_two_tones/README.md) | Combine two sine waves into one signal. |
| 07 | [Scale Amplitude](01_Basic/07_amplitude_scale/README.md) | Change signal loudness by multiplying samples. |
| 08 | [Normalize Audio](01_Basic/08_normalize_audio/README.md) | Scale audio so its peak reaches a target level. |
| 09 | [Clip a Signal](01_Basic/09_clip_signal/README.md) | Limit sample values to a safe range. |
| 10 | [Reverse Audio](01_Basic/10_reverse_audio/README.md) | Play samples in reverse order. |
| 11 | [Concatenate Audio Segments](01_Basic/11_concatenate_audio/README.md) | Join multiple audio clips into one sequence. |
| 12 | [Repeat an Audio Clip](01_Basic/12_repeat_audio/README.md) | Loop a short clip several times. |
| 13 | [Trim Leading and Trailing Silence](01_Basic/13_trim_silence/README.md) | Remove quiet samples from the start and end of a signal. |
| 14 | [Split Audio into Chunks](01_Basic/14_split_audio_chunks/README.md) | Divide a long signal into fixed-size chunks. |
| 15 | [Apply a Fade In](01_Basic/15_fade_in/README.md) | Gradually ramp the signal from silence to full volume. |
| 16 | [Apply a Fade Out](01_Basic/16_fade_out/README.md) | Gradually ramp the signal down to silence. |
| 17 | [Convert Stereo to Mono](01_Basic/17_stereo_to_mono/README.md) | Average two channels into a single mono signal. |
| 18 | [Convert Mono to Stereo](01_Basic/18_mono_to_stereo/README.md) | Duplicate a mono signal into left and right channels. |
| 19 | [Resample with Linear Interpolation](01_Basic/19_resample_linear/README.md) | Change sample rate using simple linear interpolation. |
| 20 | [Change Playback Speed](01_Basic/20_change_speed/README.md) | Speed up audio by dropping samples (simple method). |
| 21 | [Add a Simple Echo](01_Basic/21_add_echo/README.md) | Mix a delayed copy of the signal back into itself. |
| 22 | [Add Noise at Target SNR](01_Basic/22_add_noise_snr/README.md) | Mix Gaussian noise into a clean tone at a chosen SNR. |
| 23 | [Compute RMS Energy](01_Basic/23_compute_rms_energy/README.md) | Measure the average energy of an audio signal. |
| 24 | [Compute Zero Crossing Rate](01_Basic/24_zero_crossing_rate/README.md) | Count how often a waveform crosses zero. |
| 25 | [Signal Statistics Report](01_Basic/25_signal_statistics/README.md) | Print a compact statistical summary of an audio signal. |
| 26 | [Write a WAV File](01_Basic/26_write_wav_file/README.md) | Save a generated tone to a WAV file using the stdlib wave module. |
| 27 | [Read a WAV File](01_Basic/27_read_wav_file/README.md) | Write then read a WAV file and verify the samples round-trip. |
| 28 | [Inspect WAV Metadata](01_Basic/28_wav_metadata/README.md) | Print format metadata from a WAV file. |
| 29 | [Generate a Chirp Signal](01_Basic/29_generate_chirp/README.md) | Sweep frequency from low to high over time. |
| 30 | [Generate a DTMF Tone](01_Basic/30_dtmf_tone/README.md) | Create a dual-tone like a phone keypad button. |
| 31 | [Delay a Signal](01_Basic/31_delay_signal/README.md) | Shift a signal in time by padding zeros. |
| 32 | [Mix Three Tones](01_Basic/32_mix_three_tones/README.md) | Blend three sine waves into one chord-like signal. |
| 33 | [Rectify a Signal](01_Basic/33_rectify_signal/README.md) | Take absolute value of waveform samples. |
| 34 | [Invert Polarity](01_Basic/34_invert_polarity/README.md) | Flip the sign of every sample. |
| 35 | [Generate a Ramp Signal](01_Basic/35_ramp_signal/README.md) | Create a linearly increasing signal. |
| 36 | [Generate a Pulse Train](01_Basic/36_pulse_train/README.md) | Create periodic pulses. |
| 37 | [Simulate Bit Depths](01_Basic/37_bit_depth_simulation/README.md) | Compare 16-bit and 4-bit quantization. |
| 38 | [Downmix by Averaging](01_Basic/38_downmix_average/README.md) | Average multiple channels/signals into one. |
| 39 | [Pad or Trim to Length](01_Basic/39_signal_pad_trim/README.md) | Make a signal exactly a target length. |
| 40 | [Energy Envelope](01_Basic/40_energy_envelope/README.md) | Compute a smoothed energy envelope. |
| 41 | [Simple Noise Gate](01_Basic/41_simple_gate/README.md) | Mute samples below a threshold. |
| 42 | [Detect Peaks in Waveform](01_Basic/42_peak_detect/README.md) | Find local maxima in a signal. |
| 43 | [RMS in dBFS](01_Basic/43_rms_dbfs/README.md) | Convert RMS level to dBFS. |
| 44 | [Odd vs Even Harmonics](01_Basic/44_odd_even_harmonics/README.md) | Build signals from odd or even harmonics. |
| 45 | [Int16 PCM Roundtrip](01_Basic/45_int16_pcm_roundtrip/README.md) | Convert float audio to int16 and back. |
| 46 | [Segment Energy Table](01_Basic/46_audio_segment_energy/README.md) | Report energy per fixed segment. |
| 47 | [Tone and Silence Pattern](01_Basic/47_tone_and_silence_pattern/README.md) | Create a patterned tone/silence sequence. |
| 48 | [Phase Shift a Sine](01_Basic/48_phase_shift/README.md) | Shift a sine wave by a phase offset. |
| 49 | [Normalize to Target RMS](01_Basic/49_normalize_rms/README.md) | Scale signal to a target RMS level. |
| 50 | [Aliasing Demo](01_Basic/50_aliasing_demo/README.md) | Show how undersampling can misrepresent a high frequency. |
### ⚙️ Intermediate — 50 projects

[Open the Intermediate level index](02_Intermediate/README.md)

| # | Project | What you build |
|---:|---|---|
| 01 | [Tone Study 01](02_Intermediate/01_tone_study_01/README.md) | Study a 135 Hz tone in the time domain. |
| 02 | [Tone Study 02](02_Intermediate/02_tone_study_02/README.md) | Study a 170 Hz tone in the time domain. |
| 03 | [Tone Study 03](02_Intermediate/03_tone_study_03/README.md) | Study a 205 Hz tone in the time domain. |
| 04 | [Tone Study 04](02_Intermediate/04_tone_study_04/README.md) | Study a 240 Hz tone in the time domain. |
| 05 | [Tone Study 05](02_Intermediate/05_tone_study_05/README.md) | Study a 275 Hz tone in the time domain. |
| 06 | [Tone Study 06](02_Intermediate/06_tone_study_06/README.md) | Study a 310 Hz tone in the time domain. |
| 07 | [Tone Study 07](02_Intermediate/07_tone_study_07/README.md) | Study a 345 Hz tone in the time domain. |
| 08 | [Tone Study 08](02_Intermediate/08_tone_study_08/README.md) | Study a 380 Hz tone in the time domain. |
| 09 | [Tone Study 09](02_Intermediate/09_tone_study_09/README.md) | Study a 415 Hz tone in the time domain. |
| 10 | [Tone Study 10](02_Intermediate/10_tone_study_10/README.md) | Study a 450 Hz tone in the time domain. |
| 11 | [Frame Study 01](02_Intermediate/11_frame_study_01/README.md) | Frame a signal with 210 sample windows. |
| 12 | [Frame Study 02](02_Intermediate/12_frame_study_02/README.md) | Frame a signal with 220 sample windows. |
| 13 | [Frame Study 03](02_Intermediate/13_frame_study_03/README.md) | Frame a signal with 230 sample windows. |
| 14 | [Frame Study 04](02_Intermediate/14_frame_study_04/README.md) | Frame a signal with 240 sample windows. |
| 15 | [Frame Study 05](02_Intermediate/15_frame_study_05/README.md) | Frame a signal with 250 sample windows. |
| 16 | [Frame Study 06](02_Intermediate/16_frame_study_06/README.md) | Frame a signal with 260 sample windows. |
| 17 | [Frame Study 07](02_Intermediate/17_frame_study_07/README.md) | Frame a signal with 270 sample windows. |
| 18 | [Frame Study 08](02_Intermediate/18_frame_study_08/README.md) | Frame a signal with 280 sample windows. |
| 19 | [Frame Study 09](02_Intermediate/19_frame_study_09/README.md) | Frame a signal with 290 sample windows. |
| 20 | [Frame Study 10](02_Intermediate/20_frame_study_10/README.md) | Frame a signal with 300 sample windows. |
| 21 | [Window Study 01](02_Intermediate/21_window_study_01/README.md) | Apply a hamming window to a speech frame. |
| 22 | [Window Study 02](02_Intermediate/22_window_study_02/README.md) | Apply a hanning window to a speech frame. |
| 23 | [Window Study 03](02_Intermediate/23_window_study_03/README.md) | Apply a blackman window to a speech frame. |
| 24 | [Window Study 04](02_Intermediate/24_window_study_04/README.md) | Apply a hamming window to a speech frame. |
| 25 | [Window Study 05](02_Intermediate/25_window_study_05/README.md) | Apply a hanning window to a speech frame. |
| 26 | [Window Study 06](02_Intermediate/26_window_study_06/README.md) | Apply a blackman window to a speech frame. |
| 27 | [Window Study 07](02_Intermediate/27_window_study_07/README.md) | Apply a hamming window to a speech frame. |
| 28 | [Window Study 08](02_Intermediate/28_window_study_08/README.md) | Apply a hanning window to a speech frame. |
| 29 | [Filter Study 01](02_Intermediate/29_filter_study_01/README.md) | Apply a low-pass FIR filter with 600 Hz cutoff. |
| 30 | [Filter Study 02](02_Intermediate/30_filter_study_02/README.md) | Apply a low-pass FIR filter with 800 Hz cutoff. |
| 31 | [Filter Study 03](02_Intermediate/31_filter_study_03/README.md) | Apply a low-pass FIR filter with 1000 Hz cutoff. |
| 32 | [Filter Study 04](02_Intermediate/32_filter_study_04/README.md) | Apply a low-pass FIR filter with 1200 Hz cutoff. |
| 33 | [Filter Study 05](02_Intermediate/33_filter_study_05/README.md) | Apply a low-pass FIR filter with 1400 Hz cutoff. |
| 34 | [Filter Study 06](02_Intermediate/34_filter_study_06/README.md) | Apply a low-pass FIR filter with 1600 Hz cutoff. |
| 35 | [Filter Study 07](02_Intermediate/35_filter_study_07/README.md) | Apply a low-pass FIR filter with 1800 Hz cutoff. |
| 36 | [Mel Study 01](02_Intermediate/36_mel_study_01/README.md) | Build a 15-band Mel filterbank. |
| 37 | [Mel Study 02](02_Intermediate/37_mel_study_02/README.md) | Build a 20-band Mel filterbank. |
| 38 | [Mel Study 03](02_Intermediate/38_mel_study_03/README.md) | Build a 25-band Mel filterbank. |
| 39 | [Mel Study 04](02_Intermediate/39_mel_study_04/README.md) | Build a 30-band Mel filterbank. |
| 40 | [Mel Study 05](02_Intermediate/40_mel_study_05/README.md) | Build a 35-band Mel filterbank. |
| 41 | [FFT Study 01](02_Intermediate/41_fft_study_01/README.md) | Find the spectral peak of a 290 Hz tone. |
| 42 | [FFT Study 02](02_Intermediate/42_fft_study_02/README.md) | Find the spectral peak of a 380 Hz tone. |
| 43 | [FFT Study 03](02_Intermediate/43_fft_study_03/README.md) | Find the spectral peak of a 470 Hz tone. |
| 44 | [FFT Study 04](02_Intermediate/44_fft_study_04/README.md) | Find the spectral peak of a 560 Hz tone. |
| 45 | [FFT Study 05](02_Intermediate/45_fft_study_05/README.md) | Find the spectral peak of a 650 Hz tone. |
| 46 | [DTW Sequence Alignment](02_Intermediate/46_dtw_sequence_01/README.md) | Align two similar sequences with dynamic time warping. |
| 47 | [Energy VAD Threshold](02_Intermediate/47_vad_threshold_01/README.md) | Detect speech frames with an RMS threshold. |
| 48 | [Autocorrelation Pitch](02_Intermediate/48_pitch_autocorr_01/README.md) | Estimate pitch from autocorrelation peaks. |
| 49 | [Nearest Feature Match](02_Intermediate/49_nearest_feature_01/README.md) | Classify a feature vector by nearest template. |
| 50 | [Nearest Feature Match II](02_Intermediate/50_nearest_feature_02/README.md) | Classify a darker feature vector by nearest template. |
### 🚀 Advanced — 50 projects

[Open the Advanced level index](03_Advanced/README.md)

| # | Project | What you build |
|---:|---|---|
| 01 | [Mel Advanced 01](03_Advanced/01_mel_advanced_01/README.md) | Compute 15 log-Mel bands for speech features. |
| 02 | [Mel Advanced 02](03_Advanced/02_mel_advanced_02/README.md) | Compute 18 log-Mel bands for speech features. |
| 03 | [Mel Advanced 03](03_Advanced/03_mel_advanced_03/README.md) | Compute 21 log-Mel bands for speech features. |
| 04 | [Mel Advanced 04](03_Advanced/04_mel_advanced_04/README.md) | Compute 24 log-Mel bands for speech features. |
| 05 | [Mel Advanced 05](03_Advanced/05_mel_advanced_05/README.md) | Compute 27 log-Mel bands for speech features. |
| 06 | [Mel Advanced 06](03_Advanced/06_mel_advanced_06/README.md) | Compute 30 log-Mel bands for speech features. |
| 07 | [Mel Advanced 07](03_Advanced/07_mel_advanced_07/README.md) | Compute 33 log-Mel bands for speech features. |
| 08 | [Mel Advanced 08](03_Advanced/08_mel_advanced_08/README.md) | Compute 36 log-Mel bands for speech features. |
| 09 | [Mel Advanced 09](03_Advanced/09_mel_advanced_09/README.md) | Compute 39 log-Mel bands for speech features. |
| 10 | [Mel Advanced 10](03_Advanced/10_mel_advanced_10/README.md) | Compute 42 log-Mel bands for speech features. |
| 11 | [Pitch Advanced 01](03_Advanced/11_pitch_advanced_01/README.md) | Estimate pitch of a 158 Hz voice-like tone. |
| 12 | [Pitch Advanced 02](03_Advanced/12_pitch_advanced_02/README.md) | Estimate pitch of a 176 Hz voice-like tone. |
| 13 | [Pitch Advanced 03](03_Advanced/13_pitch_advanced_03/README.md) | Estimate pitch of a 194 Hz voice-like tone. |
| 14 | [Pitch Advanced 04](03_Advanced/14_pitch_advanced_04/README.md) | Estimate pitch of a 212 Hz voice-like tone. |
| 15 | [Pitch Advanced 05](03_Advanced/15_pitch_advanced_05/README.md) | Estimate pitch of a 230 Hz voice-like tone. |
| 16 | [Pitch Advanced 06](03_Advanced/16_pitch_advanced_06/README.md) | Estimate pitch of a 248 Hz voice-like tone. |
| 17 | [Pitch Advanced 07](03_Advanced/17_pitch_advanced_07/README.md) | Estimate pitch of a 266 Hz voice-like tone. |
| 18 | [Pitch Advanced 08](03_Advanced/18_pitch_advanced_08/README.md) | Estimate pitch of a 284 Hz voice-like tone. |
| 19 | [Pitch Advanced 09](03_Advanced/19_pitch_advanced_09/README.md) | Estimate pitch of a 302 Hz voice-like tone. |
| 20 | [Pitch Advanced 10](03_Advanced/20_pitch_advanced_10/README.md) | Estimate pitch of a 320 Hz voice-like tone. |
| 21 | [VAD Advanced 01](03_Advanced/21_vad_advanced_01/README.md) | Run energy VAD on a 205 Hz speech segment. |
| 22 | [VAD Advanced 02](03_Advanced/22_vad_advanced_02/README.md) | Run energy VAD on a 230 Hz speech segment. |
| 23 | [VAD Advanced 03](03_Advanced/23_vad_advanced_03/README.md) | Run energy VAD on a 255 Hz speech segment. |
| 24 | [VAD Advanced 04](03_Advanced/24_vad_advanced_04/README.md) | Run energy VAD on a 280 Hz speech segment. |
| 25 | [VAD Advanced 05](03_Advanced/25_vad_advanced_05/README.md) | Run energy VAD on a 305 Hz speech segment. |
| 26 | [VAD Advanced 06](03_Advanced/26_vad_advanced_06/README.md) | Run energy VAD on a 330 Hz speech segment. |
| 27 | [VAD Advanced 07](03_Advanced/27_vad_advanced_07/README.md) | Run energy VAD on a 355 Hz speech segment. |
| 28 | [VAD Advanced 08](03_Advanced/28_vad_advanced_08/README.md) | Run energy VAD on a 380 Hz speech segment. |
| 29 | [VAD Advanced 09](03_Advanced/29_vad_advanced_09/README.md) | Run energy VAD on a 405 Hz speech segment. |
| 30 | [VAD Advanced 10](03_Advanced/30_vad_advanced_10/README.md) | Run energy VAD on a 430 Hz speech segment. |
| 31 | [DTW Advanced 01](03_Advanced/31_dtw_advanced_01/README.md) | Align speech-like sequences of length 10. |
| 32 | [DTW Advanced 02](03_Advanced/32_dtw_advanced_02/README.md) | Align speech-like sequences of length 12. |
| 33 | [DTW Advanced 03](03_Advanced/33_dtw_advanced_03/README.md) | Align speech-like sequences of length 14. |
| 34 | [DTW Advanced 04](03_Advanced/34_dtw_advanced_04/README.md) | Align speech-like sequences of length 16. |
| 35 | [DTW Advanced 05](03_Advanced/35_dtw_advanced_05/README.md) | Align speech-like sequences of length 18. |
| 36 | [DTW Advanced 06](03_Advanced/36_dtw_advanced_06/README.md) | Align speech-like sequences of length 20. |
| 37 | [DTW Advanced 07](03_Advanced/37_dtw_advanced_07/README.md) | Align speech-like sequences of length 22. |
| 38 | [DTW Advanced 08](03_Advanced/38_dtw_advanced_08/README.md) | Align speech-like sequences of length 24. |
| 39 | [DTW Advanced 09](03_Advanced/39_dtw_advanced_09/README.md) | Align speech-like sequences of length 26. |
| 40 | [DTW Advanced 10](03_Advanced/40_dtw_advanced_10/README.md) | Align speech-like sequences of length 28. |
| 41 | [GMM Advanced 01](03_Advanced/41_gmm_advanced_01/README.md) | Score energy observations with a 2-component GMM variant 1. |
| 42 | [GMM Advanced 02](03_Advanced/42_gmm_advanced_02/README.md) | Score energy observations with a 2-component GMM variant 2. |
| 43 | [GMM Advanced 03](03_Advanced/43_gmm_advanced_03/README.md) | Score energy observations with a 2-component GMM variant 3. |
| 44 | [GMM Advanced 04](03_Advanced/44_gmm_advanced_04/README.md) | Score energy observations with a 2-component GMM variant 4. |
| 45 | [HMM Advanced 01](03_Advanced/45_hmm_advanced_01/README.md) | Decode silence/speech states with Viterbi variant 1. |
| 46 | [HMM Advanced 02](03_Advanced/46_hmm_advanced_02/README.md) | Decode silence/speech states with Viterbi variant 2. |
| 47 | [HMM Advanced 03](03_Advanced/47_hmm_advanced_03/README.md) | Decode silence/speech states with Viterbi variant 3. |
| 48 | [HMM Advanced 04](03_Advanced/48_hmm_advanced_04/README.md) | Decode silence/speech states with Viterbi variant 4. |
| 49 | [Spectral Subtraction 01](03_Advanced/49_specsub_advanced_01/README.md) | Reduce noise with spectral subtraction variant 1. |
| 50 | [Spectral Subtraction 02](03_Advanced/50_specsub_advanced_02/README.md) | Reduce noise with spectral subtraction variant 2. |
### 🧪 Expert — 50 projects

[Open the Expert level index](04_Expert/README.md)

| # | Project | What you build |
|---:|---|---|
| 01 | [Pipeline Expert 01](04_Expert/01_pipeline_expert_01/README.md) | Run a pre-emphasis plus VAD pipeline on a 180 Hz signal. |
| 02 | [Pipeline Expert 02](04_Expert/02_pipeline_expert_02/README.md) | Run a pre-emphasis plus VAD pipeline on a 210 Hz signal. |
| 03 | [Pipeline Expert 03](04_Expert/03_pipeline_expert_03/README.md) | Run a pre-emphasis plus VAD pipeline on a 240 Hz signal. |
| 04 | [Pipeline Expert 04](04_Expert/04_pipeline_expert_04/README.md) | Run a pre-emphasis plus VAD pipeline on a 270 Hz signal. |
| 05 | [Pipeline Expert 05](04_Expert/05_pipeline_expert_05/README.md) | Run a pre-emphasis plus VAD pipeline on a 300 Hz signal. |
| 06 | [Pipeline Expert 06](04_Expert/06_pipeline_expert_06/README.md) | Run a pre-emphasis plus VAD pipeline on a 330 Hz signal. |
| 07 | [Pipeline Expert 07](04_Expert/07_pipeline_expert_07/README.md) | Run a pre-emphasis plus VAD pipeline on a 360 Hz signal. |
| 08 | [Pipeline Expert 08](04_Expert/08_pipeline_expert_08/README.md) | Run a pre-emphasis plus VAD pipeline on a 390 Hz signal. |
| 09 | [Pipeline Expert 09](04_Expert/09_pipeline_expert_09/README.md) | Run a pre-emphasis plus VAD pipeline on a 420 Hz signal. |
| 10 | [Pipeline Expert 10](04_Expert/10_pipeline_expert_10/README.md) | Run a pre-emphasis plus VAD pipeline on a 450 Hz signal. |
| 11 | [Enhance Expert 01](04_Expert/11_enhance_expert_01/README.md) | Denoise a signal with moving-average enhancement variant 1. |
| 12 | [Enhance Expert 02](04_Expert/12_enhance_expert_02/README.md) | Denoise a signal with moving-average enhancement variant 2. |
| 13 | [Enhance Expert 03](04_Expert/13_enhance_expert_03/README.md) | Denoise a signal with moving-average enhancement variant 3. |
| 14 | [Enhance Expert 04](04_Expert/14_enhance_expert_04/README.md) | Denoise a signal with moving-average enhancement variant 4. |
| 15 | [Enhance Expert 05](04_Expert/15_enhance_expert_05/README.md) | Denoise a signal with moving-average enhancement variant 5. |
| 16 | [Enhance Expert 06](04_Expert/16_enhance_expert_06/README.md) | Denoise a signal with moving-average enhancement variant 6. |
| 17 | [Enhance Expert 07](04_Expert/17_enhance_expert_07/README.md) | Denoise a signal with moving-average enhancement variant 7. |
| 18 | [Enhance Expert 08](04_Expert/18_enhance_expert_08/README.md) | Denoise a signal with moving-average enhancement variant 8. |
| 19 | [Enhance Expert 09](04_Expert/19_enhance_expert_09/README.md) | Denoise a signal with moving-average enhancement variant 9. |
| 20 | [Enhance Expert 10](04_Expert/20_enhance_expert_10/README.md) | Denoise a signal with moving-average enhancement variant 10. |
| 21 | [Vocoder Expert 01](04_Expert/21_vocoder_expert_01/README.md) | Synthesize voiced speech with 120 Hz pitch. |
| 22 | [Vocoder Expert 02](04_Expert/22_vocoder_expert_02/README.md) | Synthesize voiced speech with 140 Hz pitch. |
| 23 | [Vocoder Expert 03](04_Expert/23_vocoder_expert_03/README.md) | Synthesize voiced speech with 160 Hz pitch. |
| 24 | [Vocoder Expert 04](04_Expert/24_vocoder_expert_04/README.md) | Synthesize voiced speech with 180 Hz pitch. |
| 25 | [Vocoder Expert 05](04_Expert/25_vocoder_expert_05/README.md) | Synthesize voiced speech with 200 Hz pitch. |
| 26 | [Vocoder Expert 06](04_Expert/26_vocoder_expert_06/README.md) | Synthesize voiced speech with 220 Hz pitch. |
| 27 | [Vocoder Expert 07](04_Expert/27_vocoder_expert_07/README.md) | Synthesize voiced speech with 240 Hz pitch. |
| 28 | [Vocoder Expert 08](04_Expert/28_vocoder_expert_08/README.md) | Synthesize voiced speech with 260 Hz pitch. |
| 29 | [Vocoder Expert 09](04_Expert/29_vocoder_expert_09/README.md) | Synthesize voiced speech with 280 Hz pitch. |
| 30 | [Vocoder Expert 10](04_Expert/30_vocoder_expert_10/README.md) | Synthesize voiced speech with 300 Hz pitch. |
| 31 | [TTS Expert 01](04_Expert/31_tts_expert_01/README.md) | Generate two synthetic vowel segments at 202 Hz. |
| 32 | [TTS Expert 02](04_Expert/32_tts_expert_02/README.md) | Generate two synthetic vowel segments at 224 Hz. |
| 33 | [TTS Expert 03](04_Expert/33_tts_expert_03/README.md) | Generate two synthetic vowel segments at 246 Hz. |
| 34 | [TTS Expert 04](04_Expert/34_tts_expert_04/README.md) | Generate two synthetic vowel segments at 268 Hz. |
| 35 | [TTS Expert 05](04_Expert/35_tts_expert_05/README.md) | Generate two synthetic vowel segments at 290 Hz. |
| 36 | [TTS Expert 06](04_Expert/36_tts_expert_06/README.md) | Generate two synthetic vowel segments at 312 Hz. |
| 37 | [TTS Expert 07](04_Expert/37_tts_expert_07/README.md) | Generate two synthetic vowel segments at 334 Hz. |
| 38 | [TTS Expert 08](04_Expert/38_tts_expert_08/README.md) | Generate two synthetic vowel segments at 356 Hz. |
| 39 | [TTS Expert 09](04_Expert/39_tts_expert_09/README.md) | Generate two synthetic vowel segments at 378 Hz. |
| 40 | [TTS Expert 10](04_Expert/40_tts_expert_10/README.md) | Generate two synthetic vowel segments at 400 Hz. |
| 41 | [Keyword Expert 01](04_Expert/41_keyword_expert_01/README.md) | Spot a keyword with template matching variant 1. |
| 42 | [Keyword Expert 02](04_Expert/42_keyword_expert_02/README.md) | Spot a keyword with template matching variant 2. |
| 43 | [Keyword Expert 03](04_Expert/43_keyword_expert_03/README.md) | Spot a keyword with template matching variant 3. |
| 44 | [Keyword Expert 04](04_Expert/44_keyword_expert_04/README.md) | Spot a keyword with template matching variant 4. |
| 45 | [Speaker Expert 01](04_Expert/45_speaker_expert_01/README.md) | Identify a speaker from RMS and centroid variant 1. |
| 46 | [Speaker Expert 02](04_Expert/46_speaker_expert_02/README.md) | Identify a speaker from RMS and centroid variant 2. |
| 47 | [Speaker Expert 03](04_Expert/47_speaker_expert_03/README.md) | Identify a speaker from RMS and centroid variant 3. |
| 48 | [Speaker Expert 04](04_Expert/48_speaker_expert_04/README.md) | Identify a speaker from RMS and centroid variant 4. |
| 49 | [DTW Expert System](04_Expert/49_dtw_expert_01/README.md) | Align speech-like sequences with DTW in an end-to-end demo. |
| 50 | [DTW Expert System II](04_Expert/50_dtw_expert_02/README.md) | Align longer speech-like sequences with DTW. |

---

<div align="center">

[🌱 Basic](01_Basic/README.md) · [⚙️ Intermediate](02_Intermediate/README.md) · [🚀 Advanced](03_Advanced/README.md) · [🧪 Expert](04_Expert/README.md) · [🏠 Home](../README.md)

</div>
