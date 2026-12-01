
class ConversationMonitoringAgent:

    def __init__(self):
        self.agent_name = "Conversation Monitoring Agent"

    def analyze_conversation(self, messages):

        if not messages:
            return {
                "agent": self.agent_name,
                "status": "No conversation available",
                "total_messages": 0,
                "total_words": 0
            }

        total_messages = len(messages)

        total_words = sum(
            len(message.split()) for message in messages
        )

        repeated_messages = []

        for message in set(messages):
            if messages.count(message) > 1:
                repeated_messages.append(message)

        long_messages = []

        for index, message in enumerate(messages):
            if len(message.split()) > 100:
                long_messages.append({
                    "message_number": index + 1,
                    "word_count": len(message.split())
                })

        report = {
            "agent": self.agent_name,
            "status": "Conversation analysed successfully",
            "total_messages": total_messages,
            "total_words": total_words,
            "average_words_per_message": round(
                total_words / total_messages, 2
            ),
            "repeated_messages": repeated_messages,
            "long_messages": long_messages
        }

        return report
