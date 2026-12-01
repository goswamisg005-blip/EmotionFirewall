
class ThreatAssessmentAgent:

    def __init__(self):
        self.agent_name = "Threat Assessment Agent"

    def assess_threat(self, threat_result, risk_result):

        # Get threat information
        threat_messages = threat_result.get("threat_messages", 0)

        total_messages = threat_result.get("total_messages", 0)

        # Get risk information
        risk_score = risk_result.get("risk_score", 0)
        risk_level = risk_result.get("risk_level", "Low")

        # Determine threat severity
        if risk_score >= 60 or threat_messages >= 4:
            severity = "Critical"
            recommendation = "Immediate security review required."

        elif risk_score >= 30 or threat_messages >= 2:
            severity = "High"
            recommendation = "Review detected threats carefully."

        elif risk_score > 0 or threat_messages > 0:
            severity = "Medium"
            recommendation = "Monitor the conversation for suspicious activity."

        else:
            severity = "Low"
            recommendation = "No significant threats detected."

        # Calculate threat frequency
        if total_messages > 0:
            threat_percentage = round(
                (threat_messages / total_messages) * 100, 2
            )
        else:
            threat_percentage = 0

        # Generate assessment report
        report = {
            "agent": self.agent_name,
            "total_messages": total_messages,
            "threat_messages": threat_messages,
            "threat_percentage": threat_percentage,
            "risk_score": risk_score,
            "risk_level": risk_level,
            "threat_severity": severity,
            "recommendation": recommendation
        }

        return report
