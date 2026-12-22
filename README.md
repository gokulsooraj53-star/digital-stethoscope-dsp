# 🩺 Digital Stethoscope: Adaptive Wavelet-Regression Auscultation

![MCU](https://img.shields.io/badge/MCU-STM32%20Black%20Pill%20(Cortex--M4)-1f2328?style=flat-square&logo=stmicroelectronics)
![Python](https://img.shields.io/badge/Python-NumPy%20·%20SciPy%20·%20PyWavelets-1f2328?style=flat-square&logo=python)
![ML](https://img.shields.io/badge/ML-scikit--learn-c8a24a?style=flat-square&logo=scikitlearn&logoColor=white)
![Heart R²](https://img.shields.io/badge/heart%20threshold%20R²-0.625-5ef2a8?style=flat-square&labelColor=0b1f17)
![Lung R²](https://img.shields.io/badge/lung%20threshold%20R²-0.637-5ef2a8?style=flat-square&labelColor=0b1f17)

> **Adaptive Wavelet-Regression Based Cardiorespiratory Auscultation System.** An STM32 captures chest sounds
> through a MAX4466 mic amplifier; Python DSP + ML separates the heart and lung sounds from noise.

```mermaid
flowchart LR
    MIC["MAX4466<br/>mic amp"] --> ADC["STM32 ADC"] -- UART --> PC["Python"]
    PC --> BP["Band-pass<br/>+ resample"] --> DWT["Symlet-15 DWT"]
    DWT --> ML["Regression →<br/>threshold m"] --> TH["Soft threshold<br/>λ = m·σ"] --> IDWT["Inverse DWT"]
    IDWT --> H["❤️ Heart"]
    IDWT --> L["🫁 Lung"]
```

<p align="center">
  <img src="docs/stethoscope.jpg" alt="The finished digital stethoscope, held up by hand" height="420"/>
  <img src="docs/stm32-black-pill.jpg" alt="STM32 Black Pill mounted on the stethoscope tube" height="420"/>
</p>

🎧 **Listen:** [heart_original.wav](heart_original.wav) → [heart_denoised.wav](heart_denoised.wav) · [lung_original.wav](lung_original.wav) → [lung_denoised.wav](lung_denoised.wav)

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

The models were tested with 5-fold cross-validation on **145 recording sets from a clinical manikin** (the public
HLS-CMDS dataset, credited below) with added hallway noise. All versions of a recording stay in the same fold.

The Gradient Boosting model achieved:

- **Heart threshold multiplier:** R² = 0.625
- **Lung threshold multiplier:** R² = 0.637
- Captured approximately 88% of the oracle improvement for heart sound extraction.
- Captured approximately 82% of the oracle improvement for lung sound extraction.
- Outperformed the BayesShrink baseline on approximately 82% of heart recordings and 77% of lung recordings.

R² measures how well the model predicts the wavelet threshold multiplier, not the sound quality. The recordings
cover 10 heart and 6 lung sound types, and the same types appear in training and test folds, so results on new
sound types may be lower. Nothing here has been tested on patients.

### Dataset

Y. Torabi, S. Shirani and J. P. Reilly, "Descriptor: Heart and Lung Sounds Dataset Recorded from a Clinical Manikin
using Digital Stethoscope (HLS-CMDS)," *IEEE Data Descriptions*, 2025.
[doi:10.1109/IEEEDATA.2025.3566012](https://doi.org/10.1109/IEEEDATA.2025.3566012). Licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The recordings were resampled, mixed and had noise added.

## Repository guide

| File | Purpose |
|---|---|
| `record_and_plot.py` | Record audio from the STM32 over serial and plot the waveform |
| `digital_stethoscope.py` | Main pipeline: record → filter → adaptive wavelet denoise → save WAV |
| `app.py` + `index.html` | Local Flask web dashboard around the pipeline |
| `build_heart_dataset.py` / `build_lung_dataset.py` | Build training datasets from mixed recordings + ambient noise |
| `train_stage1_d1_d4.py` / `stage1_lung_multiplier.py` | Train the threshold-multiplier regressors (cross-validation grouped by recording) |
| `*_model.joblib` | Trained models used at inference time |
| `*_original.wav` / `*_denoised.wav` | Before / after audio samples |

## Quick start

```bash
pip install -r requirements.txt
python app.py --port COM3        # STM32 serial port; dashboard opens at http://127.0.0.1:5000
```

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
