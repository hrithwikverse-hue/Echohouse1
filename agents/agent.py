import uuid
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
from enum import Enum
import random

class EmotionalState(Enum):
    NEUTRAL = 0.0
    HAPPY = 0.5
    ANGRY = -0.8
    FEARFUL = -0.6
    EXCITED = 0.8
    SAD = -0.5
    CONFIDENT = 0.7
    ANXIOUS = -0.4

@dataclass
class AgentPersonality:
    name: str
    role: str
    traits: Dict[str, float]
    communication_style: str
    emotional_tendencies: Dict[str, float]

@dataclass
class AgentMemory:
    id: str
    content: str
    emotional_weight: float
    timestamp: float
    related_to: List[str] = field(default_factory=list)

class AIAgent:
    def __init__(self, personality: AgentPersonality):
        self.id = str(uuid.uuid4())
        self.personality = personality
        self.current_emotion: float = 0.0
        self.memories: List[AgentMemory] = []
        self.goals: List[str] = []
        self.biases: List[str] = []
        self.relationships: Dict[str, str] = {}
        
    def generate_response(self, context: str, other_agents: List['AIAgent']) -> str:
        traits = self.personality.traits
        emotion_factor = self.current_emotion
        response_templates = {
            "analytical": f"[Analyzing {self.personality.role} perspective] Based on data patterns, I observe that {context[:50]}...",
            "emotional": f"[Reacting emotionally as {self.personality.role}] I feel strongly about this! The situation with {context[:30]}...",
            "logical": f"[Logical {self.personality.role} thinking] From reasoning standpoint: {context[:50]} suggests...",
            "intuitive": f"[Intuitive {self.personality.role} insight] I sense that {context[:40]} indicates...",
        }
        style = self.personality.communication_style
        return response_templates.get(style, f"[{self.personality.role}] Considering the input: {context[:50]}...")
    
    def update_emotion(self, stimulus: str, intensity: float):
        emotion_map = {
            "conflict": -0.3,
            "agreement": 0.3,
            "challenge": -0.2,
            "validation": 0.4,
        }
        delta = emotion_map.get(stimulus, 0.0) * intensity
        self.current_emotion = max(-1.0, min(1.0, self.current_emotion + delta))
    
    def add_memory(self, content: str, emotional_weight: float, related_ids: List[str] = None):
        memory = AgentMemory(
            id=str(uuid.uuid4()),
            content=content,
            emotional_weight=emotional_weight,
            timestamp=uuid.uuid1().time,
            related_to=related_ids or []
        )
        self.memories.append(memory)