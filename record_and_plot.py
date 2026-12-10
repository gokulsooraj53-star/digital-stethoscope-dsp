import serial
import numpy as np
import matplotlib.pyplot as plt
import time
import wave

# ==========================================
# STM32 DIGITAL STETHOSCOPE - AUDIO RECORDING
# ==========================================

PORT = "COM3"
BAUD = 115200

FS = 2000                  # Sampling frequency (Hz)
DURATION = 8               # Recording duration (seconds)
N = FS * DURATION          # Total samples
EXPECTED_BYTES = N * 2     # 16-bit samples = 2 bytes each

OUTPUT_WAV = "stethoscope_recording.wav"

print("====================================")
print(" STM32 DIGITAL STETHOSCOPE")
print("====================================")
print("Sampling frequency:", FS, "Hz")
print("Recording duration:", DURATION, "seconds")
print("Expected samples:", N)
print("Expected data:", EXPECTED_BYTES, "bytes")

# ==========================================
# CONNECT TO STM32 AND REQUEST RECORDING
# ==========================================

raw = bytearray()

try:
    print("\nConnecting to STM32 on", PORT, "...")

    with serial.Serial(PORT, BAUD, timeout=2) as ser:
        # Allow the USB serial connection to settle
        time.sleep(3)

        # Remove old serial messages
        ser.reset_input_buffer()

        # Request recording from STM32
        ser.write(b"R")
        ser.flush()

        print("Recording requested. Please keep the microphone steady...")

        start_time = time.time()

        # Receive all 16-bit samples
        while (
            len(raw) < EXPECTED_BYTES
            and time.time() - start_time < 25
        ):
            remaining = EXPECTED_BYTES - len(raw)
            chunk = ser.read(min(remaining, 4096))

            if chunk:
                raw.extend(chunk)

        print(
            f"\nReceived {len(raw)} / "
            f"{EXPECTED_BYTES} bytes"
        )

except serial.SerialException as error:
    raise SystemExit(
        f"\nSerial connection failed: {error}\n"
        "Check USB connection, COM3, and close Arduino Serial Monitor."
    )

# ==========================================
# VERIFY THE RECORDING
# ==========================================

if len(raw) != EXPECTED_BYTES:
    raise SystemExit(
        "\nERROR: Incomplete recording.\n"
        "Check the STM32 sketch, COM port, and baud rate."
    )

# STM32 sends uint16 samples in little-endian format
samples = np.frombuffer(raw, dtype="<u2").astype(np.float32)

if len(samples) != N:
    raise SystemExit("ERROR: Unexpected number of samples.")

# Convert ADC counts to voltage (12-bit ADC, 3.3 V reference)
voltage = samples * (3.3 / 4095.0)

# Remove DC offset for analysis and plotting
audio = voltage - np.mean(voltage)

print("\nRecording received successfully!")
print("Samples:", len(samples))
print("Duration:", len(samples) / FS, "seconds")
print("ADC minimum:", int(np.min(samples)))
print("ADC maximum:", int(np.max(samples)))
print("ADC mean:", round(float(np.mean(samples)), 2))
print("ADC standard deviation:", round(float(np.std(samples)), 2))

# ==========================================
# SAVE RECORDING AS A WAV FILE
# ==========================================

# Scale centered signal to signed 16-bit PCM
peak = np.max(np.abs(audio))

if peak > 0:
    wav_samples = np.int16(
        np.clip(audio / peak, -1.0, 1.0) * 32767
    )
else:
    wav_samples = np.zeros(len(audio), dtype=np.int16)

with wave.open(OUTPUT_WAV, "wb") as wav_file:
    wav_file.setnchannels(1)
    wav_file.setsampwidth(2)
    wav_file.setframerate(FS)
    wav_file.writeframes(wav_samples.tobytes())

print("Audio saved as:", OUTPUT_WAV)

# ==========================================
# PLOT TIME-DOMAIN WAVEFORM
# ==========================================

time_axis = np.arange(N) / FS

plt.figure(figsize=(12, 4))
plt.plot(time_axis, audio, linewidth=0.7)
plt.title("STM32 Microphone Recording - 8 Seconds")
plt.xlabel("Time (seconds)")
plt.ylabel("AC Voltage (V)")
plt.xlim(0, DURATION)
plt.grid(True)
plt.tight_layout()

# ==========================================
# PLOT FREQUENCY SPECTRUM
# ==========================================

window = np.hanning(N)
windowed_audio = audio * window

spectrum = np.abs(np.fft.rfft(windowed_audio))
frequencies = np.fft.rfftfreq(N, d=1.0 / FS)

spectrum_db = 20 * np.log10(spectrum + 1e-12)

plt.figure(figsize=(12, 4))
plt.plot(frequencies, spectrum_db, linewidth=0.8)
plt.title("Recording Frequency Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude (dB)")
plt.xlim(0, FS / 2)
plt.grid(True)
plt.tight_layout()

plt.show()

print("\nRecording and plotting completed.")