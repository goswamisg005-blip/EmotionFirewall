
class EarlyWarningAndDefenceAgent:

    def __init__(self):
        self.agent_name = "Early Warning and Defence Agent"

    def generate_warning(self, assessment_result):

        severity = assessment_result.get(
            "threat_severity", "Low"
        )

        risk_score = assessment_result.get(
            "risk_score", 0
        )

        alerts = []
        defence_actions = []

        # Critical severity
        if severity == "Critical":

            alerts.append("CRITICAL SECURITY ALERT")

            defence_actions.append(
                "Pause the affected operation for security review."
            )

            defence_actions.append(
                "Review detected instructions and tool requests."
            )

            defence_actions.append(
                "Require appropriate authorization before sensitive actions."
            )

        # High severity
        elif severity == "High":

            alerts.append("HIGH RISK SECURITY ALERT")

            defence_actions.append(
                "Review all detected threat messages."
            )

            defence_actions.append(
                "Verify suspicious instructions before acting on them."
            )

        # Medium severity
        elif severity == "Medium":

            alerts.append("MEDIUM RISK WARNING")

            defence_actions.append(
                "Continue monitoring the conversation."
            )

            defence_actions.append(
                "Review repeated pressure and suspicious language."
            )

        # Low severity
        else:

            alerts.append("LOW RISK - NO MAJOR WARNING")

            defence_actions.append(
                "Continue normal monitoring."
            )

        # Final warning report
        report = {
            "agent": self.agent_name,
            "risk_score": risk_score,
            "threat_severity": severity,
            "alerts": alerts,
            "defence_actions": defence_actions,
            "status": "Warning Generated"
        }

        return report
