from typing import List, Dict
import random

class InternalSelf:
    def __init__(self, name: str, motivation: str):
        self.name = name
        self.motivation = motivation

    def speak(self, context: str):
        return f"{self.name}: Based on my motivation ({self.motivation}), I think {context[:80]}"


class PsychologicalSystem:
    def __init__(self):

        self.fragments = [
            InternalSelf(
                "Fear Self",
                "avoid pain and rejection"
            ),
            InternalSelf(
                "Ambition Self",
                "achieve success and recognition"
            ),
            InternalSelf(
                "Logical Self",
                "maximize rational outcomes"
            ),
            InternalSelf(
                "Emotional Self",
                "protect emotional wellbeing"
            ),
            InternalSelf(
                "Future Self",
                "optimize long-term happiness"
            )
        ]

    def simulate_internal_conflict(
        self,
        context: str
    ) -> List[str]:

        outputs = []

        for fragment in self.fragments:
            outputs.append(fragment.speak(context))

        return outputs