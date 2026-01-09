from speech_utils import analyze_audio
from burnout_logic import assess_burnout

# Use the locked doctor demo audio
result = analyze_audio("doctor_reflection_demo_v1.ogg")

burnout = assess_burnout(
    speech_rate=result["speech_rate"],
    word_count=result["word_count"],
    text=result["text"]
)

print("\n----- Azure Speech Output -----")
print("Text:", result["text"])
print("Speech Rate:", result["speech_rate"])
print("Word Count:", result["word_count"])

print("\n----- Burnout Risk Assessment -----")
print("Risk Level:", burnout["risk_level"])
print("Score:", burnout["score"])
print("Reasons:")
for r in burnout["reasons"]:
    print("-", r)
