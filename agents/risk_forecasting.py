
class RiskForecastingAgent:

    def __init__(self):
        self.agent_name = "Risk Forecasting Agent"

    def forecast_risk(self, emotion_result, behaviour_result, threat_result):

        # Count messages containing emotional indicators
        emotion_messages = sum(
            1 for item in emotion_result.get("analysis", [])
            if item.get("detected_indicators")
        )

        # Count pressure and repeated messages
        pressure_count = len(
            behaviour_result.get("pressure_messages", [])
        )

        repeated_count = len(
            behaviour_result.get("repeated_messages", [])
        )

        # Count threat-containing messages
        threat_count = threat_result.get("threat_messages", 0)

        # Calculate individual risk points
        emotion_points = min(20, emotion_messages * 5)

        behaviour_points = min(
            25,
            pressure_count * 5 + repeated_count * 5
        )

        threat_points = min(55, threat_count * 15)

        # Calculate total risk score
        risk_score = min(
            100,
            emotion_points + behaviour_points + threat_points
        )

        # Determine risk level
        if risk_score < 30:
            risk_level = "Low"
        elif risk_score < 60:
            risk_level = "Medium"
        else:
            risk_level = "High"

        # Generate report
        report = {
            "agent": self.agent_name,
            "risk_score": risk_score,
            "risk_level": risk_level,
            "emotion_points": emotion_points,
            "behaviour_points": behaviour_points,
            "threat_points": threat_points,
            "emotion_messages": emotion_messages,
            "pressure_messages": pressure_count,
            "repeated_messages": repeated_count,
            "threat_messages": threat_count,
            "note": "Rule-based heuristic risk estimate, not a verified prediction."
        }

        return report
