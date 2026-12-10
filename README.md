# Adaptive Wavelet-Regression Based Cardiorespiratory Auscultation System

## Overview

This project presents an **adaptive digital stethoscope system** designed to extract and separate heart and lung sounds from noisy chest recordings using Digital Signal Processing (DSP) and Machine Learning techniques.

Traditional auscultation recordings often contain overlapping cardiac and respiratory sounds, along with environmental noise, making accurate analysis difficult. Conventional wavelet denoising methods use fixed thresholding techniques, which may not perform effectively under varying noise conditions.

To overcome this limitation, this project introduces an **adaptive wavelet-regression approach** that predicts optimal wavelet threshold multipliers based on signal characteristics, enabling more effective heart and lung sound extraction.

## Key Features

- **Heart and Lung Sound Separation:** Extracts cardiac and respiratory components from a single-channel auscultation recording.
- **Adaptive Wavelet Denoising:** Uses Symlet-15 Discrete Wavelet Transform (DWT) with adaptive soft thresholding.
- **Machine Learning-Based Threshold Prediction:** Uses Ridge Regression and Gradient Boosting models to predict optimal threshold multipliers for individual wavelet subbands.
- **Noise Estimation:** Estimates noise levels using Median Absolute Deviation (MAD).
- **STM32 Integration:** Implements the digital stethoscope acquisition pipeline using an STM32 microcontroller.
- **Signal Analysis:** Supports waveform, FFT and spectrogram-based visualization.

## Technical Workflow

1. Audio acquisition through a microphone connected to the STM32.
2. Signal resampling and band-pass filtering.
3. Symlet-15 wavelet decomposition.
4. Noise estimation using MAD.
5. Feature extraction from wavelet coefficients.
6. Regression-based prediction of adaptive threshold multipliers.
7. Soft thresholding and inverse wavelet reconstruction.
8. Extraction of the desired heart or lung sound.

The adaptive threshold is calculated as:

**λ = m × σ**

Where:
- λ = Adaptive threshold
- m = Regression-predicted multiplier
- σ = Estimated noise level

## Technologies Used

- Digital Signal Processing (DSP)
- Python
- NumPy and SciPy
- PyWavelets
- Scikit-learn
- Ridge Regression
- Gradient Boosting
- STM32 Microcontroller
- Serial Communication

## Results

The system was evaluated using patient-grouped 5-fold cross-validation across recordings from 145 patients.

The Gradient Boosting model achieved:

- **Heart Sound Extraction:** R² = 0.625
- **Lung Sound Extraction:** R² = 0.637
- Captured approximately 88% of the oracle improvement for heart sound extraction.
- Captured approximately 82% of the oracle improvement for lung sound extraction.
- Outperformed the BayesShrink baseline on approximately 82% of heart recordings and 77% of lung recordings.

## Applications

- Digital stethoscopes
- Remote patient monitoring
- Cardiac and respiratory sound analysis
- Portable auscultation systems
- Computer-assisted medical screening

## Future Improvements

- Complete on-device deployment and optimization of trained regression models on STM32.
- Real-time performance evaluation, including memory, latency and power consumption.
- Testing with larger clinical datasets and real-world overlapping heart and lung recordings.
- Integration of automated abnormal heart and lung sound classification.

---

**Project Domain:** Digital Signal Processing | Machine Learning | Embedded Systems | Biomedical Signal Processing

**Developed as part of:** 24ECJ502 – Digital Signal Processing Project

**Institution:** TKM College of Engineering, Kollam
