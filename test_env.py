from dotenv import load_dotenv
import os

load_dotenv()

print("Speech Key Loaded:", bool(os.getenv("AZURE_SPEECH_KEY")))
print("Speech Region:", os.getenv("AZURE_SPEECH_REGION"))
print("OpenAI Key Loaded:", bool(os.getenv("AZURE_OPENAI_KEY")))
