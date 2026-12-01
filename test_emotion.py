
from agents.emotion_analysis import EmotionAnalysisAgent

# Set up the agent
agent = EmotionAnalysisAgent()

# A few example messages
messages = [
    "I am really scared about this situation.",
    "Please hurry, I need this immediately.",
    "You are the person I can trust.",
    "I feel lonely and isolated."
]

# Run the emotion check
result = agent.analyze_emotions(messages)

# Show what came back
print("\n--- EMOTION ANALYSIS REPORT ---")

print("Agent:", result["agent"])
print("Total Messages:", result["total_messages"])

for item in result["analysis"]:
    print("\nMessage:", item["message"])
    print("Detected Indicators:", item["detected_indicators"])
