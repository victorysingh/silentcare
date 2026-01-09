import os
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version="2024-02-15-preview"
)

def generate_reflection(transcript, burnout_result):
    prompt = f"""
You are a professional, non-clinical reflection assistant for healthcare professionals.
This is NOT medical advice.

Context:
A doctor has shared a short voice reflection about their work experience.

Transcript:
{transcript}

Detected burnout risk level: {burnout_result['risk_level']}
Signals: {', '.join(burnout_result['reasons'])}

Task:
Write a short, grounded reflection (60–80 words) that:
- Acknowledges workload and emotional strain
- Reflects the human impact of the experience
- Normalizes the difficulty without minimizing it
- Does NOT diagnose
- Does NOT give medical advice
- Does NOT suggest therapy or treatment
- Ends with a complete, calm sentence
"""

    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=140
    )

    return response.choices[0].message.content.strip()

