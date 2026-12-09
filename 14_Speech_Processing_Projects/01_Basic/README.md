<div align="center">

# 🌱 Basic Speech Processing Projects

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Projects](https://img.shields.io/badge/Projects-50-111827?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)

**50 runnable projects, one folder each, no downloads and no microphone required.**

Audio and waveform fundamentals: generate, read, write, inspect and transform signals.

[Speech Home](../README.md) · [🌱 Basic](../01_Basic/README.md) · [⚙️ Intermediate](../02_Intermediate/README.md) · [🚀 Advanced](../03_Advanced/README.md) · [🧪 Expert](../04_Expert/README.md)

</div>

---

## Project catalog

| # | Project | What you build |
|---:|---|---|
| 01 | [Generate a Sine Wave](01_generate_sine_wave/README.md) | Create a pure 440 Hz tone and report its basic properties. |
| 02 | [Generate a Square Wave](02_generate_square_wave/README.md) | Synthesise a square wave and measure its harmonic-rich shape. |
| 03 | [Generate a Sawtooth Wave](03_generate_sawtooth_wave/README.md) | Build a sawtooth waveform from a phase ramp. |
| 04 | [Generate White Noise](04_generate_white_noise/README.md) | Create random noise with a flat distribution. |
| 05 | [Generate Silence](05_generate_silence/README.md) | Create a silent buffer and verify it contains only zeros. |
| 06 | [Mix Two Tones](06_mix_two_tones/README.md) | Combine two sine waves into one signal. |
| 07 | [Scale Amplitude](07_amplitude_scale/README.md) | Change signal loudness by multiplying samples. |
| 08 | [Normalize Audio](08_normalize_audio/README.md) | Scale audio so its peak reaches a target level. |
| 09 | [Clip a Signal](09_clip_signal/README.md) | Limit sample values to a safe range. |
| 10 | [Reverse Audio](10_reverse_audio/README.md) | Play samples in reverse order. |
| 11 | [Concatenate Audio Segments](11_concatenate_audio/README.md) | Join multiple audio clips into one sequence. |
| 12 | [Repeat an Audio Clip](12_repeat_audio/README.md) | Loop a short clip several times. |
| 13 | [Trim Leading and Trailing Silence](13_trim_silence/README.md) | Remove quiet samples from the start and end of a signal. |
| 14 | [Split Audio into Chunks](14_split_audio_chunks/README.md) | Divide a long signal into fixed-size chunks. |
| 15 | [Apply a Fade In](15_fade_in/README.md) | Gradually ramp the signal from silence to full volume. |
| 16 | [Apply a Fade Out](16_fade_out/README.md) | Gradually ramp the signal down to silence. |
| 17 | [Convert Stereo to Mono](17_stereo_to_mono/README.md) | Average two channels into a single mono signal. |
| 18 | [Convert Mono to Stereo](18_mono_to_stereo/README.md) | Duplicate a mono signal into left and right channels. |
| 19 | [Resample with Linear Interpolation](19_resample_linear/README.md) | Change sample rate using simple linear interpolation. |
| 20 | [Change Playback Speed](20_change_speed/README.md) | Speed up audio by dropping samples (simple method). |
| 21 | [Add a Simple Echo](21_add_echo/README.md) | Mix a delayed copy of the signal back into itself. |
| 22 | [Add Noise at Target SNR](22_add_noise_snr/README.md) | Mix Gaussian noise into a clean tone at a chosen SNR. |
| 23 | [Compute RMS Energy](23_compute_rms_energy/README.md) | Measure the average energy of an audio signal. |
| 24 | [Compute Zero Crossing Rate](24_zero_crossing_rate/README.md) | Count how often a waveform crosses zero. |
| 25 | [Signal Statistics Report](25_signal_statistics/README.md) | Print a compact statistical summary of an audio signal. |
| 26 | [Write a WAV File](26_write_wav_file/README.md) | Save a generated tone to a WAV file using the stdlib wave module. |
| 27 | [Read a WAV File](27_read_wav_file/README.md) | Write then read a WAV file and verify the samples round-trip. |
| 28 | [Inspect WAV Metadata](28_wav_metadata/README.md) | Print format metadata from a WAV file. |
| 29 | [Generate a Chirp Signal](29_generate_chirp/README.md) | Sweep frequency from low to high over time. |
| 30 | [Generate a DTMF Tone](30_dtmf_tone/README.md) | Create a dual-tone like a phone keypad button. |
| 31 | [Delay a Signal](31_delay_signal/README.md) | Shift a signal in time by padding zeros. |
| 32 | [Mix Three Tones](32_mix_three_tones/README.md) | Blend three sine waves into one chord-like signal. |
| 33 | [Rectify a Signal](33_rectify_signal/README.md) | Take absolute value of waveform samples. |
| 34 | [Invert Polarity](34_invert_polarity/README.md) | Flip the sign of every sample. |
| 35 | [Generate a Ramp Signal](35_ramp_signal/README.md) | Create a linearly increasing signal. |
| 36 | [Generate a Pulse Train](36_pulse_train/README.md) | Create periodic pulses. |
| 37 | [Simulate Bit Depths](37_bit_depth_simulation/README.md) | Compare 16-bit and 4-bit quantization. |
| 38 | [Downmix by Averaging](38_downmix_average/README.md) | Average multiple channels/signals into one. |
| 39 | [Pad or Trim to Length](39_signal_pad_trim/README.md) | Make a signal exactly a target length. |
| 40 | [Energy Envelope](40_energy_envelope/README.md) | Compute a smoothed energy envelope. |
| 41 | [Simple Noise Gate](41_simple_gate/README.md) | Mute samples below a threshold. |
| 42 | [Detect Peaks in Waveform](42_peak_detect/README.md) | Find local maxima in a signal. |
| 43 | [RMS in dBFS](43_rms_dbfs/README.md) | Convert RMS level to dBFS. |
| 44 | [Odd vs Even Harmonics](44_odd_even_harmonics/README.md) | Build signals from odd or even harmonics. |
| 45 | [Int16 PCM Roundtrip](45_int16_pcm_roundtrip/README.md) | Convert float audio to int16 and back. |
| 46 | [Segment Energy Table](46_audio_segment_energy/README.md) | Report energy per fixed segment. |
| 47 | [Tone and Silence Pattern](47_tone_and_silence_pattern/README.md) | Create a patterned tone/silence sequence. |
| 48 | [Phase Shift a Sine](48_phase_shift/README.md) | Shift a sine wave by a phase offset. |
| 49 | [Normalize to Target RMS](49_normalize_rms/README.md) | Scale signal to a target RMS level. |
| 50 | [Aliasing Demo](50_aliasing_demo/README.md) | Show how undersampling can misrepresent a high frequency. |

---

<div align="center">

[Speech Home](../README.md) · [🌱 Basic](../01_Basic/README.md) · [⚙️ Intermediate](../02_Intermediate/README.md) · [🚀 Advanced](../03_Advanced/README.md) · [🧪 Expert](../04_Expert/README.md)

</div>
