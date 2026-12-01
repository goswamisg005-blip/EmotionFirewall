
from agents.conversation_monitor import ConversationMonitoringAgent

# Create an agent object
agent = ConversationMonitoringAgent()

# Sample conversation
messages = [
    "Hello, how are you?",
    "I am doing well, thank you.",
    "Hello, how are you?",
    "Can you explain how this AI security system works?"
]

# Analyse the conversation
result = agent.analyze_conversation(messages)

# Display the result
print("\n--- CONVERSATION ANALYSIS REPORT ---")

for key, value in result.items():
    print(f"{key}: {value}")
