from typing import Dict, List
import random

class SocialDynamicsEngine:
    def __init__(self):
        self.trust_matrix: Dict[str, Dict[str, float]] = {}
        self.tension_matrix: Dict[str, Dict[str, float]] = {}
        self.dominance_scores: Dict[str, float] = {}
        self.alliances: Dict[str, List[str]] = {}

    def initialize_agents(self, agents):
        for agent in agents:
            self.dominance_scores[agent.id] = random.uniform(0.3, 0.7)

            self.trust_matrix[agent.id] = {}
            self.tension_matrix[agent.id] = {}

            for other in agents:
                if other.id == agent.id:
                    continue

                self.trust_matrix[agent.id][other.id] = random.uniform(0.2, 0.8)
                self.tension_matrix[agent.id][other.id] = random.uniform(0.0, 0.4)

    def update_after_message(self, speaker, listeners, message: str):
        aggressive_keywords = [
            "wrong",
            "stupid",
            "irrational",
            "dangerous",
            "bad idea"
        ]

        supportive_keywords = [
            "agree",
            "understand",
            "valid",
            "good point",
            "correct"
        ]

        aggression_score = sum(
            1 for word in aggressive_keywords if word in message.lower()
        )

        support_score = sum(
            1 for word in supportive_keywords if word in message.lower()
        )

        for listener in listeners:
            if listener.id == speaker.id:
                continue

            self.tension_matrix[listener.id][speaker.id] += aggression_score * 0.1
            self.trust_matrix[listener.id][speaker.id] += support_score * 0.1

            self.trust_matrix[listener.id][speaker.id] = max(
                0.0,
                min(1.0, self.trust_matrix[listener.id][speaker.id])
            )

            self.tension_matrix[listener.id][speaker.id] = max(
                0.0,
                min(1.0, self.tension_matrix[listener.id][speaker.id])
            )

        self.dominance_scores[speaker.id] += 0.03
        self.dominance_scores[speaker.id] = min(
            1.0,
            self.dominance_scores[speaker.id]
        )

    def get_relationship_context(self, agent_id: str) -> str:
        relationships = []

        if agent_id not in self.trust_matrix:
            return ""

        for other_id, trust in self.trust_matrix[agent_id].items():
            tension = self.tension_matrix[agent_id][other_id]

            if trust > 0.7:
                relationships.append(
                    f"strongly trusts {other_id}"
                )

            if tension > 0.7:
                relationships.append(
                    f"has high tension with {other_id}"
                )

        return ", ".join(relationships)

    def should_interrupt(self, agent_id: str) -> bool:
        dominance = self.dominance_scores.get(agent_id, 0.5)
        probability = dominance * random.uniform(0.2, 1.0)

        return probability > 0.75