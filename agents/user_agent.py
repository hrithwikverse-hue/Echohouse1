import random
from typing import List, Dict, Any
import uuid

class UserAgent:
    def __init__(self, user_profile: Dict[str, Any] = None):
        self.id = str(uuid.uuid4())
        self.emotional_thinking = user_profile.get("emotional_thinking", "")
        self.fears = user_profile.get("fears", [])
        self.insecurities = user_profile.get("insecurities", [])
        self.ambitions = user_profile.get("ambitions", [])
        self.hidden_desires = user_profile.get("hidden_desires", [])
        self.logical_reasoning = user_profile.get("logical_reasoning", "")
        self.internal_conflicts = user_profile.get("internal_conflicts", [])
    
    def generate_inner_monologue(self, debate_context: str) -> str:
        perspectives = []
        
        if self.fears:
            fear = random.choice(self.fears)
            perspectives.append(f"[Fearful inner voice] What if {fear}?")
        
        if self.ambitions:
            ambition = random.choice(self.ambitions)
            perspectives.append(f"[Ambitious self] This aligns with my goal to {ambition}")
        
        if self.logical_reasoning:
            perspectives.append(f"[Logical mind] From a rational standpoint: {self.logical_reasoning}")
        
        return " ".join(perspectives)
    
    def update_profile(self, trait: str, value: Any):
        if trait == "fears":
            self.fears.append(value)
        elif trait == "ambitions":
            self.ambitions.append(value)
        elif trait == "insecurities":
            self.insecurities.append(value)