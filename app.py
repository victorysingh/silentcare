import streamlit as st
from speech_utils import analyze_audio
from burnout_logic import assess_burnout
from openai_reflection import generate_reflection
import tempfile
import time

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="SilentCare – Early Burnout Signal Detection",
    page_icon="🩺",
    layout="centered"
)

# ------------------ Header ------------------
st.title("🩺 SilentCare")
st.caption("Early burnout signal detection for healthcare professionals using voice reflections")

st.markdown(
    """
SilentCare helps doctors recognize early signs of emotional strain through short voice reflections.
It does **not diagnose** and does **not replace medical professionals**.
"""
)

st.divider()

# ------------------ Upload Section ------------------
st.subheader("🎙 Upload Voice Reflection")
st.write("Upload a short audio reflection recorded after a shift. Supported formats: WAV, MP3, OGG")

uploaded_file = st.file_uploader(
    "Choose an audio file",
    type=["wav", "mp3", "ogg"],
    label_visibility="collapsed"
)

# ------------------ Processing ------------------
if uploaded_file is not None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(uploaded_file.read())
        audio_path = tmp.name

    st.audio(uploaded_file)

    st.divider()

    if st.button("Analyze Reflection", use_container_width=True):
        status = st.status("Processing reflection...", expanded=True)

        with status:
            st.write("🔍 Transcribing voice input...")
            time.sleep(0.4)
            result = analyze_audio(audio_path)

            st.write("📊 Detecting stress and workload signals...")
            time.sleep(0.4)
            burnout = assess_burnout(
                speech_rate=result["speech_rate"],
                word_count=result["word_count"],
                text=result["text"]
            )

            st.write("💬 Generating reflective insight...")
            time.sleep(0.4)
            reflection = generate_reflection(
                transcript=result["text"],
                burnout_result=burnout
            )

            status.update(label="Analysis complete", state="complete")

        # ------------------ Results ------------------
        st.divider()

        st.subheader("📝 Transcription")
        st.write(result["text"])

        st.subheader("🔥 Burnout Risk Level")
        st.markdown(f"**{burnout['risk_level']}**  _(Score: {burnout['score']})_")

        st.subheader("📌 Signals Detected")
        if burnout["reasons"]:
            for r in burnout["reasons"]:
                st.write(f"• {r}")
        else:
            st.write("No strong burnout indicators detected in this reflection.")

        st.subheader("💬 AI Reflection")
        st.write(reflection)

        st.divider()

        st.caption(
            "SilentCare provides reflective awareness only. It does not offer medical diagnosis or treatment."
        )
