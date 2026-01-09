SilentCare – AI-Powered Burnout Detection System

SilentCare is a web-based AI system designed to analyze short voice reflections and detect early indicators of burnout and stress using speech patterns and semantic analysis. The project demonstrates an end-to-end AI pipeline combining audio processing, heuristic analysis, and large language models to generate supportive, non-clinical feedback.

Problem Statement

Burnout often manifests in subtle ways before becoming critical. Traditional surveys and self-reporting methods fail to capture real-time emotional and cognitive stress. SilentCare explores whether speech patterns and semantic signals can provide early awareness through AI-driven reflection.

System Overview

User Audio Input
→ FFmpeg Preprocessing (format normalization)
→ Azure Speech-to-Text (transcription)
→ Local Heuristic Analysis (speech metrics + keyword signals)
→ Azure OpenAI (semantic reflection generation)
→ Supportive Feedback Output

Key Features

Voice-based input (30–60 second reflections)

Audio preprocessing using FFmpeg

Speech rate and word count analysis

Heuristic burnout indicators (pacing, withdrawal, keywords)

AI-generated empathetic, non-clinical feedback

Web-based interface using Streamlit

Tech Stack

Python 3.11+

Streamlit

Azure Speech-to-Text

Azure OpenAI

FFmpeg

python-dotenv

Project Structure

silentcare/
├── app.py
├── speech_utils.py
├── burnout_logic.py
├── openai_reflection.py
├── .env
└── requirements.txt

How It Works

User uploads a short voice file

Audio is converted to required format using FFmpeg

Azure Speech transcribes the audio

Speech metrics are calculated

Heuristic logic evaluates burnout indicators

Transcript and risk score are sent to Azure OpenAI

Supportive feedback is generated and displayed

Design Principles

Interpretability over black-box models

Non-clinical positioning (no diagnosis)

Modular pipeline architecture

Low-friction user experience

What I Learned

End-to-end AI pipeline design

Azure AI service integration

Audio preprocessing for cloud services

Heuristic logic implementation

Prompt engineering for controlled output

Important Note

SilentCare is a technical exploration project. It does not provide medical diagnosis or treatment.

Future Scope

Real-time audio recording

Session trend analysis

Domain adaptation (interviews, coaching)

Mobile-first interface
