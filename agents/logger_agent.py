
import json
from datetime import datetime


class LoggerAgent:

    def __init__(self):
        self.agent_name = "Logger Agent"
        self.log_file = "emotion_firewall_logs.json"

    def log_results(self, results):

        # Create log entry
        log_entry = {
            "timestamp": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "agent": self.agent_name,
            "results": results
        }

        # Read existing logs
        try:
            with open(self.log_file, "r") as file:
                logs = json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            logs = []

        # Add new log entry
        logs.append(log_entry)

        # Save updated logs
        with open(self.log_file, "w") as file:
            json.dump(logs, file, indent=4)

        return {
            "status": "Success",
            "message": "Results recorded successfully.",
            "log_file": self.log_file
        }
