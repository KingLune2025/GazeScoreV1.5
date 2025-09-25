import crepe
import sounddevice as sd
import numpy as np

# Sampling parameters
fs = 16000  # CREPE default sampling rate
block_size = 1024

def audio_callback(indata, frames, time, status):
    if status:
        print(status)
    # indata shape: (block_size, 1)
    audio = indata[:, 0]
    # predict pitch
    time_steps, frequency, confidence, activation = crepe.predict(audio, fs, viterbi=True)
    # pick highest confidence
    if np.max(confidence) > 0.5:
        f = frequency[np.argmax(confidence)]
        midi_note = 69 + 12 * np.log2(f / 440.0)
        print(f"Frequency: {f:.2f} Hz, MIDI: {round(midi_note)}")

# Start microphone stream
with sd.InputStream(channels=1, samplerate=fs, blocksize=block_size, callback=audio_callback):
    print("Listening... Press Ctrl+C to stop")
    while True:
        sd.sleep(1000)
