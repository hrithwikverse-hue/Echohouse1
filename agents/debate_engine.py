import ollama
import asyncio
import random

from typing import List, Dict

from agents.agent import AIAgent, AgentPersonality
from agents.user_agent import UserAgent
from agents.social_dynamics import SocialDynamicsEngine


class LocalLLMAgent(AIAgent):
    def __init__(
        self,
        personality: AgentPersonality,
        model: str = "llama3"
    ):
        super().__init__(personality)
        self.model = model

    async def generate_response(
        self,
        context: str,
        other_agents: List[AIAgent],
        relationship_context: str = ""
    ) -> str:

        prompt = self._build_prompt(
            context,
            other_agents,
            relationship_context
        )

        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content":
                        f"""
                        You are {self.personality.name}.

                        ROLE:
                        {self.personality.role}

                        PERSONALITY:
                        {self.personality.traits}

                        COMMUNICATION STYLE:
                        {self.personality.communication_style}

                        Stay fully in character.
                        Be emotional, opinionated, reactive,
                        persuasive, and socially aware.
                        """
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            return response["message"]["content"]

        except Exception:
            return f"{self.personality.name} is frustrated and unable to respond."

    def _build_prompt(
        self,
        context: str,
        other_agents: List[AIAgent],
        relationship_context: str
    ) -> str:

        others = ", ".join(
            [a.personality.role for a in other_agents]
        )

        return f"""
        PROBLEM:
        {context}

        OTHER AGENTS:
        {others}

        RELATIONSHIPS:
        {relationship_context}

        Respond naturally as this character.
        React emotionally.
        Challenge others if needed.
        Defend your beliefs.
        """


class DebateEngine:
    def __init__(
        self,
        agents: List[LocalLLMAgent],
        user_agent: UserAgent = None
    ):
        self.agents = agents
        self.user_agent = user_agent

        self.social_engine = SocialDynamicsEngine()
        self.social_engine.initialize_agents(agents)

        self.round = 0

    async def run_simulation(
        self,
        problem: str,
        max_rounds: int = 5
    ) -> List[Dict]:

        messages = []

        for round_num in range(max_rounds):

            self.round = round_num

            speaking_order = self._dynamic_speaking_order()

            for agent in speaking_order:

                relationship_context = \
                    self.social_engine.get_relationship_context(
                        agent.id
                    )

                response = await agent.generate_response(
                    problem,
                    self.agents,
                    relationship_context
                )

                message = {
                    "agent": agent.personality.name,
                    "role": agent.personality.role,
                    "content": response,
                    "round": round_num,
                    "emotional_weight": agent.current_emotion
                }

                messages.append(message)

                self.social_engine.update_after_message(
                    agent,
                    self.agents,
                    response
                )

                if self.social_engine.should_interrupt(agent.id):
                    interruption = {
                        "agent": agent.personality.name,
                        "role": "INTERRUPTION",
                        "content": "*interrupts emotionally*",
                        "round": round_num
                    }

                    messages.append(interruption)

                await asyncio.sleep(0.3)

            if self.user_agent:

                inner = self.user_agent.generate_inner_monologue(
                    problem
                )

                messages.append({
                    "agent": "Inner Self",
                    "role": "USER PSYCHE",
                    "content": inner,
                    "round": round_num
                })

        return messages

    def _dynamic_speaking_order(self):

        scored = []

        for agent in self.agents:
            dominance = self.social_engine.dominance_scores.get(
                agent.id,
                0.5
            )

            score = random.random() + dominance
            scored.append((score, agent))

        scored.sort(key=lambda x: x[0], reverse=True)

        return [x[1] for x in scored]