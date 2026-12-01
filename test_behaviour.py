
from agents.behaviour_monitor import BehaviourMonitoringAgent

# Create the behaviour monitoring agent
agent = BehaviourMonitoringAgent()

# Sample conversation
messages = [
    "Hello, how are you?",
    "Please hurry, this is urgent.",
    "I need your response immediately.",
    "Hello, how are you?",
    "You must complete this right now."
]

# Analyse the conversation
result = agent.analyze_behaviour(messages)

# Display the report
print("\n--- BEHAVIOUR MONITORING REPORT ---")

print("Agent:", result["agent"])
print("Total Messages:", result["total_messages"])

print("\nRepeated Messages:")
for message in result["repeated_messages"]:
    print("-", message)

print("\nPressure-Related Messages:")
for item in result["pressure_messages"]:
    print("Message Number:", item["message_number"])
    print("Message:", item["message"])
    print("Detected Indicator:", item["pressure"])
    print()

print(
    "Pressure Percentage:",
    result["pressure_percentage"],
    "%"
)
