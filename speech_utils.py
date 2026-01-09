import os
import subprocess
import time
from dotenv import load_dotenv
import azure.cognitiveservices.speech as speechsdk

load_dotenv()

FFMPEG_PATH = r"C:\Users\JAIPREET SINGH\Downloads\ffmpeg-8.0.1-essentials_build\ffmpeg-8.0.1-essentials_build\bin\ffmpeg.exe"

def convert_to_wav(input_path):
    output_path = "converted.wav"
    command = [
        FFMPEG_PATH,
        "-y",
        "-i", input_path,
        "-ac", "1",
        "-ar", "16000",
        "-f", "wav",
        output_path
    ]
    subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return output_path

def analyze_audio(audio_path: str):
    speech_key = os.getenv("AZURE_SPEECH_KEY")
    region = os.getenv("AZURE_SPEECH_REGION")

    if not speech_key or not region:
        raise ValueError("Azure Speech credentials missing")

    # Convert audio safely
    clean_wav = convert_to_wav(audio_path)

    speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=region)
    speech_config.speech_recognition_language = "en-US"

    audio_config = speechsdk.audio.AudioConfig(filename=clean_wav)
    recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)

    print("🎧 Processing audio with Azure Speech...")

    start_time = time.time()
    result = recognizer.recognize_once()
    end_time = time.time()

    text = result.text or ""
    duration = max(end_time - start_time, 1)
    word_count = len(text.split())
    speech_rate = round(word_count / duration, 2)

    return {
        "text": text,
        "speech_rate": speech_rate,
        "word_count": word_count
    }
