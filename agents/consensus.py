from typing import List, Dict

class ConsensusAnalyzer:

    @staticmethod
    def analyze(messages: List[Dict]):

        positive = 0
        negative = 0

        for msg in messages:

            content = msg["content"].lower()

            if any(
                word in content
                for word in [
                    "agree",
                    "correct",
                    "good idea"
                ]
            ):
                positive += 1

            if any(
                word in content
                for word in [
                    "wrong",
                    "bad",
                    "terrible"
                ]
            ):
                negative += 1

        if positive > negative:
            return {
                "consensus": "partial agreement"
            }

        return {
            "consensus": "high conflict"
        }