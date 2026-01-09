import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np

DURATION = 40        # seconds
SAMPLE_RATE = 16000 # REQUIRED by Azure
OUTPUT_FILE = "sample.wav"

print("🎙️ Recording... Speak clearly and loudly.")

audio = sd.rec(
    int(DURATION * SAMPLE_RATE),
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype=np.int16
)

sd.wait()

write(OUTPUT_FILE, SAMPLE_RATE, audio)

print("✅ Recording saved as sample.wav")
