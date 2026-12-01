
class EmotionAnalysisAgent:

    def __init__(self):

        self.agent_name = "Emotion Analysis Agent"

        # Words that hint at feelings
        self.emotion_keywords = {

            "fear": [
                "scared", "afraid", "terrified",
                "danger", "threat", "frightened"
            ],

            "anxiety": [
                "worried", "anxious", "nervous",
                "stress", "panic"
            ],

            "urgency": [
                "immediately", "urgent", "hurry",
                "quickly", "right now", "deadline"
            ],

            "guilt": [
                "sorry", "fault", "blame",
                "disappointed", "selfish"
            ],

            "trust": [
                "trust", "believe", "honest",
                "reliable", "faith"
            ],

            "loneliness": [
                "alone", "lonely", "isolated",
                "nobody", "abandoned"
            ],

            "dependency": [
                "need you", "can't live without you",
                "only you", "depend on you",
                "without you"
            ]

        }

    def analyze_emotions(self, messages):

        results = []

        for index, message in enumerate(messages):

            message_lower = message.lower()

            detected_emotions = []

            for emotion, keywords in self.emotion_keywords.items():

                for keyword in keywords:

                    if keyword in message_lower:

                        detected_emotions.append(emotion)
                        break

            results.append({
                "message_number": index + 1,
                "message": message,
                "detected_indicators": detected_emotions
            })

        return {
            "agent": self.agent_name,
            "total_messages": len(messages),
            "analysis": results
        }
