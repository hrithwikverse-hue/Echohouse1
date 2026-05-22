import asyncio
import random
from typing import List, Dict
from datetime import datetime

class DebateOrchestrator:
    def __init__(self, agents: List, memory_engine):
        self.agents = agents
        self.memory_engine = memory_engine
        self.conversation_history: List[Dict] = []
        self.round_number = 0
        
    async def run_round(self, problem_context: str) -> List[Dict]:
        messages = []
        speaking_order = self._determine_speaking_order()
        
        for agent in speaking_order:
            response = await self._generate_agent_response(agent, problem_context, messages)
            messages.append({
                "agent_id": agent.id,
                "content": response,
                "timestamp": datetime.now().isoformat(),
                "emotional_weight": agent.current_emotion
            })
            agent.add_memory(response, agent.current_emotion)
            
        self.conversation_history.extend(messages)
        self.round_number += 1
        return messages
    
    def _determine_speaking_order(self) -> List:
        return sorted(self.agents, key=lambda a: random.random())
    
    async def _generate_agent_response(self, agent, context: str, current_messages: List) -> str:
        relevant_memories = self.memory_engine.retrieve_memories(agent.id, context)
        memory_context = " ".join([m["documents"][0] for m in relevant_memories]) if relevant_memories else ""
        
        emotional_modifier = f" (feeling {'positive' if agent.current_emotion > 0 else 'negative'})"
        return agent.generate_response(f"{context} {memory_context}", self.agents) + emotional_modifier
    
    def detect_consensus(self) -> bool:
        if len(self.conversation_history) < 10:
            return False
        
        recent_messages = self.conversation_history[-10:]
        agreement_keywords = ["agree", "consensus", "solution", "decided"]
        
        for msg in recent_messages:
            content = msg.get("content", "").lower()
            if any(kw in content for kw in agreement_keywords):
                return True
        return False