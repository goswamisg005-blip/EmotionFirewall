
class BehaviourMonitoringAgent:

    def __init__(self):

        self.agent_name = "Behaviour Monitoring Agent"

        self.pressure_keywords = [
            "hurry",
            "immediately",
            "urgent",
            "right now",
            "you must",
            "do it now",
            "no choice"
        ]

    def analyze_behaviour(self, messages):

        total_messages = len(messages)

        repeated_messages = []
        pressure_messages = []

        # Find messages that occur more than once
        repeated_message_set = set(messages)

        for message in repeated_message_set:

            if messages.count(message) > 1:
                repeated_messages.append(message)

        # Identify messages that show pressure-related language
        for index, message in enumerate(messages):

            message_lower = message.lower()

            for keyword in self.pressure_keywords:

                if keyword in message_lower:

                    pressure_messages.append({
                        "message": message,
                        "message_number": index + 1,
                        "pressure": keyword
                    })

                    break

        # Calculate pressure percentage
        pressure_message_count = len(pressure_messages)

        pressure_percentage = 0

        if total_messages > 0:

            pressure_percentage = round(
                (pressure_message_count / total_messages) * 100, 2
            )

        return {
            "agent": self.agent_name,
            "total_messages": total_messages,
            "repeated_messages": repeated_messages,
            "pressure_messages": pressure_messages,
            "pressure_percentage": pressure_percentage
        }
