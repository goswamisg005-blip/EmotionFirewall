
from agents.logger_agent import LoggerAgent

# Sample results from the system
sample_results = {
    "emotion_analysis": {
        "detected_emotions": ["anxiety", "urgency"]
    },

    "behaviour_monitoring": {
        "pressure_messages": 2,
        "repeated_messages": 1
    },

    "threat_detection": {
        "threat_messages": 2
    },

    "risk_forecasting": {
        "risk_score": 55,
        "risk_level": "Medium"
    },

    "threat_assessment": {
        "threat_severity": "High"
    },

    "early_warning": {
        "alerts": ["HIGH RISK SECURITY ALERT"]
    }
}

# Run Logger Agent
logger = LoggerAgent()

result = logger.log_results(sample_results)

print("\n========== LOGGER AGENT REPORT ==========")

for key, value in result.items():
    print(f"{key}: {value}")

print("=========================================")
