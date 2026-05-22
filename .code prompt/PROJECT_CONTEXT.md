# Full Project Context

> Generated: 2026-05-22T12:36:18.871Z
> Mode: Full Project
> Files: 19
> Total Lines: 1,041
> Total Size: 30.3 KB
> Directories: 6

---

## 📁 Folder Structure

```
Echohouse/
├── agents/
│   ├── agent.py
│   ├── consensus.py
│   ├── debate_engine.py
│   ├── orchestrator.py
│   ├── psychology.py
│   ├── social_dynamics.py
│   └── user_agent.py
├── backend/
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── index.css
│   │   └── main.tsx
│   ├── index.html
│   ├── package.json
│   ├── postcss.config.js
│   ├── tailwind.config.js
│   ├── tsconfig.json
│   └── vite.config.ts
├── memory/
│   └── engine.py
├── .gitignore
└── README.md
```

---

## 📄 Source Files

### File: `agents/agent.py`

> 73 lines | 2.6 KB

```python
 1 | import uuid
 2 | from typing import Dict, List, Any, Optional
 3 | from dataclasses import dataclass, field
 4 | from enum import Enum
 5 | import random
 6 | 
 7 | class EmotionalState(Enum):
 8 |     NEUTRAL = 0.0
 9 |     HAPPY = 0.5
10 |     ANGRY = -0.8
11 |     FEARFUL = -0.6
12 |     EXCITED = 0.8
13 |     SAD = -0.5
14 |     CONFIDENT = 0.7
15 |     ANXIOUS = -0.4
16 | 
17 | @dataclass
18 | class AgentPersonality:
19 |     name: str
20 |     role: str
21 |     traits: Dict[str, float]
22 |     communication_style: str
23 |     emotional_tendencies: Dict[str, float]
24 | 
25 | @dataclass
26 | class AgentMemory:
27 |     id: str
28 |     content: str
29 |     emotional_weight: float
30 |     timestamp: float
31 |     related_to: List[str] = field(default_factory=list)
32 | 
33 | class AIAgent:
34 |     def __init__(self, personality: AgentPersonality):
35 |         self.id = str(uuid.uuid4())
36 |         self.personality = personality
37 |         self.current_emotion: float = 0.0
38 |         self.memories: List[AgentMemory] = []
39 |         self.goals: List[str] = []
40 |         self.biases: List[str] = []
41 |         self.relationships: Dict[str, str] = {}
42 |         
43 |     def generate_response(self, context: str, other_agents: List['AIAgent']) -> str:
44 |         traits = self.personality.traits
45 |         emotion_factor = self.current_emotion
46 |         response_templates = {
47 |             "analytical": f"[Analyzing {self.personality.role} perspective] Based on data patterns, I observe that {context[:50]}...",
48 |             "emotional": f"[Reacting emotionally as {self.personality.role}] I feel strongly about this! The situation with {context[:30]}...",
49 |             "logical": f"[Logical {self.personality.role} thinking] From reasoning standpoint: {context[:50]} suggests...",
50 |             "intuitive": f"[Intuitive {self.personality.role} insight] I sense that {context[:40]} indicates...",
51 |         }
52 |         style = self.personality.communication_style
53 |         return response_templates.get(style, f"[{self.personality.role}] Considering the input: {context[:50]}...")
54 |     
55 |     def update_emotion(self, stimulus: str, intensity: float):
56 |         emotion_map = {
57 |             "conflict": -0.3,
58 |             "agreement": 0.3,
59 |             "challenge": -0.2,
60 |             "validation": 0.4,
61 |         }
62 |         delta = emotion_map.get(stimulus, 0.0) * intensity
63 |         self.current_emotion = max(-1.0, min(1.0, self.current_emotion + delta))
64 |     
65 |     def add_memory(self, content: str, emotional_weight: float, related_ids: List[str] = None):
66 |         memory = AgentMemory(
67 |             id=str(uuid.uuid4()),
68 |             content=content,
69 |             emotional_weight=emotional_weight,
70 |             timestamp=uuid.uuid1().time,
71 |             related_to=related_ids or []
72 |         )
73 |         self.memories.append(memory)
```

### File: `agents/consensus.py`

> 42 lines | 0.9 KB

```python
 1 | from typing import List, Dict
 2 | 
 3 | class ConsensusAnalyzer:
 4 | 
 5 |     @staticmethod
 6 |     def analyze(messages: List[Dict]):
 7 | 
 8 |         positive = 0
 9 |         negative = 0
10 | 
11 |         for msg in messages:
12 | 
13 |             content = msg["content"].lower()
14 | 
15 |             if any(
16 |                 word in content
17 |                 for word in [
18 |                     "agree",
19 |                     "correct",
20 |                     "good idea"
21 |                 ]
22 |             ):
23 |                 positive += 1
24 | 
25 |             if any(
26 |                 word in content
27 |                 for word in [
28 |                     "wrong",
29 |                     "bad",
30 |                     "terrible"
31 |                 ]
32 |             ):
33 |                 negative += 1
34 | 
35 |         if positive > negative:
36 |             return {
37 |                 "consensus": "partial agreement"
38 |             }
39 | 
40 |         return {
41 |             "consensus": "high conflict"
42 |         }
```

### File: `agents/debate_engine.py`

> 197 lines | 5.0 KB

```python
  1 | import ollama
  2 | import asyncio
  3 | import random
  4 | 
  5 | from typing import List, Dict
  6 | 
  7 | from agents.agent import AIAgent, AgentPersonality
  8 | from agents.user_agent import UserAgent
  9 | from agents.social_dynamics import SocialDynamicsEngine
 10 | 
 11 | 
 12 | class LocalLLMAgent(AIAgent):
 13 |     def __init__(
 14 |         self,
 15 |         personality: AgentPersonality,
 16 |         model: str = "llama3"
 17 |     ):
 18 |         super().__init__(personality)
 19 |         self.model = model
 20 | 
 21 |     async def generate_response(
 22 |         self,
 23 |         context: str,
 24 |         other_agents: List[AIAgent],
 25 |         relationship_context: str = ""
 26 |     ) -> str:
 27 | 
 28 |         prompt = self._build_prompt(
 29 |             context,
 30 |             other_agents,
 31 |             relationship_context
 32 |         )
 33 | 
 34 |         try:
 35 |             response = ollama.chat(
 36 |                 model=self.model,
 37 |                 messages=[
 38 |                     {
 39 |                         "role": "system",
 40 |                         "content":
 41 |                         f"""
 42 |                         You are {self.personality.name}.
 43 | 
 44 |                         ROLE:
 45 |                         {self.personality.role}
 46 | 
 47 |                         PERSONALITY:
 48 |                         {self.personality.traits}
 49 | 
 50 |                         COMMUNICATION STYLE:
 51 |                         {self.personality.communication_style}
 52 | 
 53 |                         Stay fully in character.
 54 |                         Be emotional, opinionated, reactive,
 55 |                         persuasive, and socially aware.
 56 |                         """
 57 |                     },
 58 |                     {
 59 |                         "role": "user",
 60 |                         "content": prompt
 61 |                     }
 62 |                 ]
 63 |             )
 64 | 
 65 |             return response["message"]["content"]
 66 | 
 67 |         except Exception:
 68 |             return f"{self.personality.name} is frustrated and unable to respond."
 69 | 
 70 |     def _build_prompt(
 71 |         self,
 72 |         context: str,
 73 |         other_agents: List[AIAgent],
 74 |         relationship_context: str
 75 |     ) -> str:
 76 | 
 77 |         others = ", ".join(
 78 |             [a.personality.role for a in other_agents]
 79 |         )
 80 | 
 81 |         return f"""
 82 |         PROBLEM:
 83 |         {context}
 84 | 
 85 |         OTHER AGENTS:
 86 |         {others}
 87 | 
 88 |         RELATIONSHIPS:
 89 |         {relationship_context}
 90 | 
 91 |         Respond naturally as this character.
 92 |         React emotionally.
 93 |         Challenge others if needed.
 94 |         Defend your beliefs.
 95 |         """
 96 | 
 97 | 
 98 | class DebateEngine:
 99 |     def __init__(
100 |         self,
101 |         agents: List[LocalLLMAgent],
102 |         user_agent: UserAgent = None
103 |     ):
104 |         self.agents = agents
105 |         self.user_agent = user_agent
106 | 
107 |         self.social_engine = SocialDynamicsEngine()
108 |         self.social_engine.initialize_agents(agents)
109 | 
110 |         self.round = 0
111 | 
112 |     async def run_simulation(
113 |         self,
114 |         problem: str,
115 |         max_rounds: int = 5
116 |     ) -> List[Dict]:
117 | 
118 |         messages = []
119 | 
120 |         for round_num in range(max_rounds):
121 | 
122 |             self.round = round_num
123 | 
124 |             speaking_order = self._dynamic_speaking_order()
125 | 
126 |             for agent in speaking_order:
127 | 
128 |                 relationship_context = \
129 |                     self.social_engine.get_relationship_context(
130 |                         agent.id
131 |                     )
132 | 
133 |                 response = await agent.generate_response(
134 |                     problem,
135 |                     self.agents,
136 |                     relationship_context
137 |                 )
138 | 
139 |                 message = {
140 |                     "agent": agent.personality.name,
141 |                     "role": agent.personality.role,
142 |                     "content": response,
143 |                     "round": round_num,
144 |                     "emotional_weight": agent.current_emotion
145 |                 }
146 | 
147 |                 messages.append(message)
148 | 
149 |                 self.social_engine.update_after_message(
150 |                     agent,
151 |                     self.agents,
152 |                     response
153 |                 )
154 | 
155 |                 if self.social_engine.should_interrupt(agent.id):
156 |                     interruption = {
157 |                         "agent": agent.personality.name,
158 |                         "role": "INTERRUPTION",
159 |                         "content": "*interrupts emotionally*",
160 |                         "round": round_num
161 |                     }
162 | 
163 |                     messages.append(interruption)
164 | 
165 |                 await asyncio.sleep(0.3)
166 | 
167 |             if self.user_agent:
168 | 
169 |                 inner = self.user_agent.generate_inner_monologue(
170 |                     problem
171 |                 )
172 | 
173 |                 messages.append({
174 |                     "agent": "Inner Self",
175 |                     "role": "USER PSYCHE",
176 |                     "content": inner,
177 |                     "round": round_num
178 |                 })
179 | 
180 |         return messages
181 | 
182 |     def _dynamic_speaking_order(self):
183 | 
184 |         scored = []
185 | 
186 |         for agent in self.agents:
187 |             dominance = self.social_engine.dominance_scores.get(
188 |                 agent.id,
189 |                 0.5
190 |             )
191 | 
192 |             score = random.random() + dominance
193 |             scored.append((score, agent))
194 | 
195 |         scored.sort(key=lambda x: x[0], reverse=True)
196 | 
197 |         return [x[1] for x in scored]
```

### File: `agents/orchestrator.py`

> 52 lines | 2.1 KB

```python
 1 | import asyncio
 2 | import random
 3 | from typing import List, Dict
 4 | from datetime import datetime
 5 | 
 6 | class DebateOrchestrator:
 7 |     def __init__(self, agents: List, memory_engine):
 8 |         self.agents = agents
 9 |         self.memory_engine = memory_engine
10 |         self.conversation_history: List[Dict] = []
11 |         self.round_number = 0
12 |         
13 |     async def run_round(self, problem_context: str) -> List[Dict]:
14 |         messages = []
15 |         speaking_order = self._determine_speaking_order()
16 |         
17 |         for agent in speaking_order:
18 |             response = await self._generate_agent_response(agent, problem_context, messages)
19 |             messages.append({
20 |                 "agent_id": agent.id,
21 |                 "content": response,
22 |                 "timestamp": datetime.now().isoformat(),
23 |                 "emotional_weight": agent.current_emotion
24 |             })
25 |             agent.add_memory(response, agent.current_emotion)
26 |             
27 |         self.conversation_history.extend(messages)
28 |         self.round_number += 1
29 |         return messages
30 |     
31 |     def _determine_speaking_order(self) -> List:
32 |         return sorted(self.agents, key=lambda a: random.random())
33 |     
34 |     async def _generate_agent_response(self, agent, context: str, current_messages: List) -> str:
35 |         relevant_memories = self.memory_engine.retrieve_memories(agent.id, context)
36 |         memory_context = " ".join([m["documents"][0] for m in relevant_memories]) if relevant_memories else ""
37 |         
38 |         emotional_modifier = f" (feeling {'positive' if agent.current_emotion > 0 else 'negative'})"
39 |         return agent.generate_response(f"{context} {memory_context}", self.agents) + emotional_modifier
40 |     
41 |     def detect_consensus(self) -> bool:
42 |         if len(self.conversation_history) < 10:
43 |             return False
44 |         
45 |         recent_messages = self.conversation_history[-10:]
46 |         agreement_keywords = ["agree", "consensus", "solution", "decided"]
47 |         
48 |         for msg in recent_messages:
49 |             content = msg.get("content", "").lower()
50 |             if any(kw in content for kw in agreement_keywords):
51 |                 return True
52 |         return False
```

### File: `agents/psychology.py`

> 49 lines | 1.2 KB

```python
 1 | from typing import List, Dict
 2 | import random
 3 | 
 4 | class InternalSelf:
 5 |     def __init__(self, name: str, motivation: str):
 6 |         self.name = name
 7 |         self.motivation = motivation
 8 | 
 9 |     def speak(self, context: str):
10 |         return f"{self.name}: Based on my motivation ({self.motivation}), I think {context[:80]}"
11 | 
12 | 
13 | class PsychologicalSystem:
14 |     def __init__(self):
15 | 
16 |         self.fragments = [
17 |             InternalSelf(
18 |                 "Fear Self",
19 |                 "avoid pain and rejection"
20 |             ),
21 |             InternalSelf(
22 |                 "Ambition Self",
23 |                 "achieve success and recognition"
24 |             ),
25 |             InternalSelf(
26 |                 "Logical Self",
27 |                 "maximize rational outcomes"
28 |             ),
29 |             InternalSelf(
30 |                 "Emotional Self",
31 |                 "protect emotional wellbeing"
32 |             ),
33 |             InternalSelf(
34 |                 "Future Self",
35 |                 "optimize long-term happiness"
36 |             )
37 |         ]
38 | 
39 |     def simulate_internal_conflict(
40 |         self,
41 |         context: str
42 |     ) -> List[str]:
43 | 
44 |         outputs = []
45 | 
46 |         for fragment in self.fragments:
47 |             outputs.append(fragment.speak(context))
48 | 
49 |         return outputs
```

### File: `agents/social_dynamics.py`

> 98 lines | 3.1 KB

```python
 1 | from typing import Dict, List
 2 | import random
 3 | 
 4 | class SocialDynamicsEngine:
 5 |     def __init__(self):
 6 |         self.trust_matrix: Dict[str, Dict[str, float]] = {}
 7 |         self.tension_matrix: Dict[str, Dict[str, float]] = {}
 8 |         self.dominance_scores: Dict[str, float] = {}
 9 |         self.alliances: Dict[str, List[str]] = {}
10 | 
11 |     def initialize_agents(self, agents):
12 |         for agent in agents:
13 |             self.dominance_scores[agent.id] = random.uniform(0.3, 0.7)
14 | 
15 |             self.trust_matrix[agent.id] = {}
16 |             self.tension_matrix[agent.id] = {}
17 | 
18 |             for other in agents:
19 |                 if other.id == agent.id:
20 |                     continue
21 | 
22 |                 self.trust_matrix[agent.id][other.id] = random.uniform(0.2, 0.8)
23 |                 self.tension_matrix[agent.id][other.id] = random.uniform(0.0, 0.4)
24 | 
25 |     def update_after_message(self, speaker, listeners, message: str):
26 |         aggressive_keywords = [
27 |             "wrong",
28 |             "stupid",
29 |             "irrational",
30 |             "dangerous",
31 |             "bad idea"
32 |         ]
33 | 
34 |         supportive_keywords = [
35 |             "agree",
36 |             "understand",
37 |             "valid",
38 |             "good point",
39 |             "correct"
40 |         ]
41 | 
42 |         aggression_score = sum(
43 |             1 for word in aggressive_keywords if word in message.lower()
44 |         )
45 | 
46 |         support_score = sum(
47 |             1 for word in supportive_keywords if word in message.lower()
48 |         )
49 | 
50 |         for listener in listeners:
51 |             if listener.id == speaker.id:
52 |                 continue
53 | 
54 |             self.tension_matrix[listener.id][speaker.id] += aggression_score * 0.1
55 |             self.trust_matrix[listener.id][speaker.id] += support_score * 0.1
56 | 
57 |             self.trust_matrix[listener.id][speaker.id] = max(
58 |                 0.0,
59 |                 min(1.0, self.trust_matrix[listener.id][speaker.id])
60 |             )
61 | 
62 |             self.tension_matrix[listener.id][speaker.id] = max(
63 |                 0.0,
64 |                 min(1.0, self.tension_matrix[listener.id][speaker.id])
65 |             )
66 | 
67 |         self.dominance_scores[speaker.id] += 0.03
68 |         self.dominance_scores[speaker.id] = min(
69 |             1.0,
70 |             self.dominance_scores[speaker.id]
71 |         )
72 | 
73 |     def get_relationship_context(self, agent_id: str) -> str:
74 |         relationships = []
75 | 
76 |         if agent_id not in self.trust_matrix:
77 |             return ""
78 | 
79 |         for other_id, trust in self.trust_matrix[agent_id].items():
80 |             tension = self.tension_matrix[agent_id][other_id]
81 | 
82 |             if trust > 0.7:
83 |                 relationships.append(
84 |                     f"strongly trusts {other_id}"
85 |                 )
86 | 
87 |             if tension > 0.7:
88 |                 relationships.append(
89 |                     f"has high tension with {other_id}"
90 |                 )
91 | 
92 |         return ", ".join(relationships)
93 | 
94 |     def should_interrupt(self, agent_id: str) -> bool:
95 |         dominance = self.dominance_scores.get(agent_id, 0.5)
96 |         probability = dominance * random.uniform(0.2, 1.0)
97 | 
98 |         return probability > 0.75
```

### File: `agents/user_agent.py`

> 38 lines | 1.5 KB

```python
 1 | import random
 2 | from typing import List, Dict, Any
 3 | import uuid
 4 | 
 5 | class UserAgent:
 6 |     def __init__(self, user_profile: Dict[str, Any] = None):
 7 |         self.id = str(uuid.uuid4())
 8 |         self.emotional_thinking = user_profile.get("emotional_thinking", "")
 9 |         self.fears = user_profile.get("fears", [])
10 |         self.insecurities = user_profile.get("insecurities", [])
11 |         self.ambitions = user_profile.get("ambitions", [])
12 |         self.hidden_desires = user_profile.get("hidden_desires", [])
13 |         self.logical_reasoning = user_profile.get("logical_reasoning", "")
14 |         self.internal_conflicts = user_profile.get("internal_conflicts", [])
15 |     
16 |     def generate_inner_monologue(self, debate_context: str) -> str:
17 |         perspectives = []
18 |         
19 |         if self.fears:
20 |             fear = random.choice(self.fears)
21 |             perspectives.append(f"[Fearful inner voice] What if {fear}?")
22 |         
23 |         if self.ambitions:
24 |             ambition = random.choice(self.ambitions)
25 |             perspectives.append(f"[Ambitious self] This aligns with my goal to {ambition}")
26 |         
27 |         if self.logical_reasoning:
28 |             perspectives.append(f"[Logical mind] From a rational standpoint: {self.logical_reasoning}")
29 |         
30 |         return " ".join(perspectives)
31 |     
32 |     def update_profile(self, trait: str, value: Any):
33 |         if trait == "fears":
34 |             self.fears.append(value)
35 |         elif trait == "ambitions":
36 |             self.ambitions.append(value)
37 |         elif trait == "insecurities":
38 |             self.insecurities.append(value)
```

### File: `backend/main.py`

> 124 lines | 3.2 KB

```python
  1 | from fastapi import FastAPI, HTTPException
  2 | from pydantic import BaseModel
  3 | from typing import List, Dict, Any, Optional
  4 | import asyncio
  5 | import uuid
  6 | from agents.debate_engine import DebateEngine, LocalLLMAgent
  7 | from agents.agent import AgentPersonality
  8 | from datetime import datetime
  9 | 
 10 | app = FastAPI(title="ECHOHOUSE - AI Decision Society")
 11 | 
 12 | class Agent(BaseModel):
 13 |     id: str
 14 |     name: str
 15 |     role: str
 16 |     personality: Dict[str, Any]
 17 |     emotional_state: Dict[str, float]
 18 |     goals: List[str]
 19 |     biases: List[str]
 20 |     memories: List[str] = []
 21 |     relationships: Dict[str, str] = {}
 22 | 
 23 | class Problem(BaseModel):
 24 |     id: str
 25 |     description: str
 26 |     agents: List[Agent]
 27 |     created_at: datetime
 28 | 
 29 | class DebateMessage(BaseModel):
 30 |     agent_id: str
 31 |     content: str
 32 |     timestamp: datetime
 33 |     emotional_weight: float
 34 |     references: List[str] = []
 35 | 
 36 | class SimulationState(BaseModel):
 37 |     problem_id: str
 38 |     messages: List[DebateMessage]
 39 |     current_speaker: Optional[str] = None
 40 |     round_number: int = 0
 41 |     consensus: Optional[str] = None
 42 | 
 43 | class CreateProblemRequest(BaseModel):
 44 |     description: str
 45 | 
 46 | problems_db: Dict[str, Problem] = {}
 47 | simulations_db: Dict[str, SimulationState] = {}
 48 | 
 49 | @app.post("/problems")
 50 | async def create_problem(
 51 |     request: CreateProblemRequest
 52 | ):
 53 |     problem_id = str(uuid.uuid4())
 54 |     problem = Problem(
 55 |         id=problem_id,
 56 |         description=request.description,
 57 |         agents=[],
 58 |         created_at=datetime.now()
 59 |     )
 60 |     problems_db[problem_id] = problem
 61 |     return {"problem_id": problem_id}
 62 | 
 63 | @app.post("/problems/{problem_id}/agents")
 64 | async def add_agent(problem_id: str, agent: Agent):
 65 |     if problem_id not in problems_db:
 66 |         raise HTTPException(status_code=404, detail="Problem not found")
 67 |     problems_db[problem_id].agents.append(agent)
 68 |     return {"status": "agent added"}
 69 | 
 70 | @app.get("/problems/{problem_id}")
 71 | async def get_problem(problem_id: str):
 72 |     if problem_id not in problems_db:
 73 |         raise HTTPException(status_code=404, detail="Problem not found")
 74 |     return problems_db[problem_id]
 75 | 
 76 | @app.post("/debate/{problem_id}/start")
 77 | async def start_debate(problem_id: str):
 78 |     if problem_id not in problems_db:
 79 |         raise HTTPException(status_code=404, detail="Problem not found")
 80 |     simulation = SimulationState(problem_id=problem_id, messages=[], round_number=0)
 81 |     simulations_db[problem_id] = simulation
 82 |     return {"status": "debate started"}
 83 | 
 84 | @app.post("/debate/{problem_id}/run")
 85 | async def run_debate(problem_id: str):
 86 | 
 87 |     if problem_id not in problems_db:
 88 |         raise HTTPException(
 89 |             status_code=404,
 90 |             detail="Problem not found"
 91 |         )
 92 | 
 93 |     problem = problems_db[problem_id]
 94 | 
 95 |     llm_agents = []
 96 | 
 97 |     for agent in problem.agents:
 98 | 
 99 |         personality = AgentPersonality(
100 |             name=agent.name,
101 |             role=agent.role,
102 |             traits=agent.personality,
103 |             communication_style="emotional",
104 |             emotional_tendencies={}
105 |         )
106 | 
107 |         llm_agent = LocalLLMAgent(
108 |             personality=personality,
109 |             model="llama3"
110 |         )
111 | 
112 |         llm_agents.append(llm_agent)
113 | 
114 |     engine = DebateEngine(llm_agents)
115 | 
116 |     messages = await engine.run_simulation(
117 |         problem.description,
118 |         max_rounds=3
119 |     )
120 | 
121 |     return {
122 |         "status": "completed",
123 |         "messages": messages
124 |     }
```

### File: `backend/requirements.txt`

> 9 lines | 0.1 KB

```text
1 | fastapi
2 | uvicorn
3 | pydantic
4 | chromadb
5 | sqlite3
6 | ollama
7 | python-dotenv
8 | numpy
9 | networkx
```

### File: `frontend/src/App.tsx`

> 170 lines | 5.6 KB

```tsx
  1 | import { useState } from 'react'
  2 | import { motion, AnimatePresence } from 'framer-motion'
  3 | 
  4 | interface Agent {
  5 |   id: string
  6 |   name: string
  7 |   role: string
  8 |   personality: Record<string, any>
  9 |   emotional_state: Record<string, number>
 10 | }
 11 | 
 12 | interface Message {
 13 |   agent_id: string
 14 |   content: string
 15 |   timestamp: string
 16 |   emotional_weight: number
 17 | }
 18 | 
 19 | interface Simulation {
 20 |   problem_id: string
 21 |   messages: Message[]
 22 |   round_number: number
 23 | }
 24 | 
 25 | function App() {
 26 |   const [problemId, setProblemId] = useState('')
 27 |   const [agents, setAgents] = useState<Agent[]>([])
 28 |   const [simulation, setSimulation] =
 29 |     useState<Simulation | null>(null)
 30 |   const [isRunning, setIsRunning] = useState(false)
 31 |   const [inputValue, setInputValue] = useState('')
 32 | 
 33 |   const createProblem = async () => {
 34 |     const res = await fetch('/api/problems', {
 35 |       method: 'POST',
 36 |       headers: { 'Content-Type': 'application/json' },
 37 |       body: JSON.stringify({ description: inputValue })
 38 |     })
 39 |     const data = await res.json()
 40 |     setProblemId(data.problem_id)
 41 |   }
 42 | 
 43 |   const addAgent = async () => {
 44 |     const newAgent = {
 45 |       id: `agent-${Date.now()}`,
 46 |       name: 'New Agent',
 47 |       role: 'Advisor',
 48 |       personality: { analytical: 0.8, empathetic: 0.5 },
 49 |       emotional_state: { valence: 0.5 },
 50 |       goals: ['Help solve the problem'],
 51 |       biases: [],
 52 |       memories: [],
 53 |       relationships: {}
 54 |     }
 55 |     await fetch(`/api/problems/${problemId}/agents`, {
 56 |       method: 'POST',
 57 |       headers: { 'Content-Type': 'application/json' },
 58 |       body: JSON.stringify(newAgent)
 59 |     })
 60 |     setAgents([...agents, newAgent])
 61 |   }
 62 | 
 63 |   return (
 64 |     <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
 65 |       <div className="container mx-auto p-4">
 66 |         <header className="text-center mb-8">
 67 |           <h1 className="text-5xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-purple-400">
 68 |             ECHOHOUSE
 69 |           </h1>
 70 |           <p className="text-slate-400 mt-2">Multiple AI minds. One human problem.</p>
 71 |         </header>
 72 | 
 73 |         {!problemId ? (
 74 |           <div className="max-w-2xl mx-auto">
 75 |             <textarea
 76 |               value={inputValue}
 77 |               onChange={(e) => setInputValue(e.target.value)}
 78 |               placeholder="Describe your problem..."
 79 |               className="w-full h-32 bg-slate-800/50 border border-slate-700 rounded-lg p-4 text-white placeholder-slate-500 resize-none"
 80 |             />
 81 |             <button
 82 |               onClick={createProblem}
 83 |               className="w-full mt-4 py-3 bg-gradient-to-r from-cyan-500 to-purple-500 rounded-lg font-semibold hover:opacity-90 transition-opacity"
 84 |             >
 85 |               Create Decision Society
 86 |             </button>
 87 |           </div>
 88 |         ) : (
 89 |           <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
 90 |             <div className="lg:col-span-1">
 91 |               <div className="bg-slate-800/30 rounded-lg p-4">
 92 |                 <h2 className="text-xl font-semibold mb-4 text-cyan-400">Agents</h2>
 93 |                 <button
 94 |                   onClick={addAgent}
 95 |                   className="w-full py-2 mb-4 bg-purple-600/50 rounded hover:bg-purple-600/70"
 96 |                 >
 97 |                   + Add Agent
 98 |                 </button>
 99 |                 <div className="space-y-2">
100 |                   {agents.map(agent => (
101 |                     <motion.div
102 |                       key={agent.id}
103 |                       className="p-3 bg-slate-700/50 rounded-lg"
104 |                       initial={{ opacity: 0, x: -20 }}
105 |                       animate={{ opacity: 1, x: 0 }}
106 |                     >
107 |                       <h3 className="font-medium text-white">{agent.role}</h3>
108 |                       <p className="text-sm text-slate-400">Emotion: {(agent.emotional_state?.valence * 100).toFixed(0)}%</p>
109 |                     </motion.div>
110 |                   ))}
111 |                 </div>
112 |               </div>
113 |             </div>
114 | 
115 |             <div className="lg:col-span-2">
116 |               <div className="bg-slate-800/30 rounded-lg p-4 h-96 overflow-y-auto">
117 |                 <AnimatePresence>
118 |                   {simulation?.messages.map((msg, i) => (
119 |                     <motion.div
120 |                       key={i}
121 |                       className="mb-4 p-3 bg-slate-700/30 rounded-lg"
122 |                       initial={{ opacity: 0, y: 20 }}
123 |                       animate={{ opacity: 1, y: 0 }}
124 |                     >
125 |                       <p className="text-white">{msg.content}</p>
126 |                       <div className="text-xs text-slate-500 mt-1">
127 |                         Emotional weight: {(msg.emotional_weight * 100).toFixed(0)}%
128 |                       </div>
129 |                     </motion.div>
130 |                   ))}
131 |                 </AnimatePresence>
132 |               </div>
133 |               <button
134 |                 onClick={async () => {
135 | 
136 |                   setIsRunning(true)
137 | 
138 |                   const res = await fetch(
139 |                     `/api/debate/${problemId}/run`,
140 |                     {
141 |                       method: 'POST'
142 |                     }
143 |                   )
144 | 
145 |                   const data = await res.json()
146 | 
147 |                   setSimulation({
148 |                     problem_id: problemId,
149 |                     messages: data.messages,
150 |                     round_number: 0
151 |                   })
152 | 
153 |                   setIsRunning(false)
154 |                 }}
155 |                 className={`mt-4 w-full py-3 rounded-lg font-semibold transition-all ${isRunning
156 |                   ? 'bg-red-600 hover:bg-red-700'
157 |                   : 'bg-green-600 hover:bg-green-700'
158 |                   }`}
159 |               >
160 |                 {isRunning ? 'Stop Debate' : 'Start Debate'}
161 |               </button>
162 |             </div>
163 |           </div>
164 |         )}
165 |       </div>
166 |     </div>
167 |   )
168 | }
169 | 
170 | export default App
```

### File: `frontend/src/index.css`

> 7 lines | 0.1 KB

```css
1 | @tailwind base;
2 | @tailwind components;
3 | @tailwind utilities;
4 | 
5 | body {
6 |   @apply bg-slate-900 text-white;
7 | }
```

### File: `frontend/src/main.tsx`

> 10 lines | 0.2 KB

```tsx
 1 | import React from 'react'
 2 | import ReactDOM from 'react-dom/client'
 3 | import App from './App'
 4 | import './index.css'
 5 | 
 6 | ReactDOM.createRoot(document.getElementById('root')!).render(
 7 |   <React.StrictMode>
 8 |     <App />
 9 |   </React.StrictMode>
10 | )
```

### File: `frontend/index.html`

> 13 lines | 0.4 KB

```html
 1 | <!DOCTYPE html>
 2 | <html lang="en">
 3 |   <head>
 4 |     <meta charset="UTF-8" />
 5 |     <link rel="icon" type="image/svg+xml" href="/vite.svg" />
 6 |     <meta name="viewport" content="width=device-width, initial-scale=1.0" />
 7 |     <title>ECHOHOUSE - AI Decision Society</title>
 8 |   </head>
 9 |   <body>
10 |     <div id="root"></div>
11 |     <script type="module" src="/src/main.tsx"></script>
12 |   </body>
13 | </html>
```

### File: `frontend/package.json`

> 27 lines | 0.6 KB

```json
 1 | {
 2 |   "name": "echohouse-frontend",
 3 |   "version": "1.0.0",
 4 |   "private": true,
 5 |   "scripts": {
 6 |     "dev": "vite",
 7 |     "build": "tsc && vite build",
 8 |     "preview": "vite preview"
 9 |   },
10 |   "dependencies": {
11 |     "framer-motion": "^10.0.0",
12 |     "pixi.js": "^8.0.0",
13 |     "react": "^18.2.0",
14 |     "react-dom": "^18.2.0"
15 |   },
16 |   "devDependencies": {
17 |     "@types/react": "^18.0.0",
18 |     "@types/react-dom": "^18.0.0",
19 |     "@vitejs/plugin-react": "^4.0.0",
20 |     "tailwindcss": "^3.4.0",
21 |     "autoprefixer": "^10.4.0",
22 |     "postcss": "^8.4.0",
23 |     "typescript": "^5.0.0",
24 |     "vite": "^5.0.0"
25 |   }
26 | }
27 |
```

### File: `frontend/postcss.config.js`

> 6 lines | 0.1 KB

```javascript
1 | module.exports = {
2 |   plugins: {
3 |     tailwindcss: {},
4 |     autoprefixer: {},
5 |   }
6 | }
```

### File: `frontend/tailwind.config.js`

> 8 lines | 0.2 KB

```javascript
1 | /** @type {import('tailwindcss').Config} */
2 | module.exports = {
3 |   content: ["./index.html", "./src/**/*.{js,jsx,ts,tsx}"],
4 |   theme: {
5 |     extend: {},
6 |   },
7 |   plugins: [],
8 | }
```

### File: `frontend/tsconfig.json`

> 27 lines | 0.6 KB

```json
 1 | {
 2 |   "compilerOptions": {
 3 |     "target": "ES2020",
 4 |     "useDefineForClassFields": true,
 5 |     "lib": ["ES2020", "DOM", "DOM.Iterable"],
 6 |     "allowJs": false,
 7 |     "skipLibCheck": true,
 8 | 
 9 |     /* Bundler mode */
10 |     "module": "ESNext",
11 |     "moduleResolution": "bundler",
12 |     "allowImportingTsExtensions": true,
13 |     "resolveJsonModule": true,
14 |     "isolatedModules": true,
15 |     "noEmit": true,
16 | 
17 |     /* Linting */
18 |     "strict": true,
19 |     "noUnusedLocals": true,
20 |     "noUnusedParameters": true,
21 |     "noFallthroughCasesInSwitch": true,
22 | 
23 |     /* React */
24 |     "jsx": "react-jsx"
25 |   },
26 |   "include": ["src"]
27 | }
```

### File: `frontend/vite.config.ts`

> 15 lines | 0.3 KB

```typescript
 1 | import { defineConfig } from 'vite'
 2 | import react from '@vitejs/plugin-react'
 3 | 
 4 | export default defineConfig({
 5 |   plugins: [react()],
 6 |   server: {
 7 |     port: 3000,
 8 |     proxy: {
 9 |       '/api': {
10 |         target: 'http://localhost:8000',
11 |         changeOrigin: true,
12 |       }
13 |     }
14 |   }
15 | })
```

### File: `memory/engine.py`

> 76 lines | 2.6 KB

```python
 1 | import chromadb
 2 | import sqlite3
 3 | import uuid
 4 | from typing import List, Dict, Any
 5 | import json
 6 | 
 7 | class MemoryEngine:
 8 |     def __init__(self, db_path: str = "./memory"):
 9 |         self.chroma_client = chromadb.PersistentClient(path=f"{db_path}/chroma")
10 |         self.sqlite_conn = sqlite3.connect(f"{db_path}/memory.db", check_same_thread=False)
11 |         self.collection = self.chroma_client.create_collection(
12 |             name="agent_memories",
13 |             metadata={"type": "conversational"}
14 |         )
15 |         self._init_sqlite()
16 |     
17 |     def _init_sqlite(self):
18 |         cursor = self.sqlite_conn.cursor()
19 |         cursor.execute('''
20 |             CREATE TABLE IF NOT EXISTS memories (
21 |                 id TEXT PRIMARY KEY,
22 |                 agent_id TEXT,
23 |                 content TEXT,
24 |                 emotional_weight REAL,
25 |                 timestamp REAL,
26 |                 tags TEXT
27 |             )
28 |         ''')
29 |         cursor.execute('''
30 |             CREATE TABLE IF NOT EXISTS relationships (
31 |                 source_agent TEXT,
32 |                 target_agent TEXT,
33 |                 relationship_type TEXT,
34 |                 strength REAL
35 |             )
36 |         ''')
37 |         self.sqlite_conn.commit()
38 |     
39 |     def store_memory(self, agent_id: str, content: str, emotional_weight: float, tags: List[str] = None):
40 |         mem_id = str(uuid.uuid4())
41 |         self.collection.add(
42 |             ids=[mem_id],
43 |             documents=[content],
44 |             metadatas=[{"agent_id": agent_id, "emotional_weight": emotional_weight}]
45 |         )
46 |         cursor = self.sqlite_conn.cursor()
47 |         cursor.execute(
48 |             "INSERT INTO memories VALUES (?, ?, ?, ?, ?, ?)",
49 |             (mem_id, agent_id, content, emotional_weight, 0, json.dumps(tags or []))
50 |         )
51 |         self.sqlite_conn.commit()
52 |         return mem_id
53 |     
54 |     def retrieve_memories(self, agent_id: str, query: str, n_results: int = 5) -> List[Dict]:
55 |         results = self.collection.query(
56 |             query_texts=[query],
57 |             n_results=n_results,
58 |             where={"agent_id": agent_id}
59 |         )
60 |         return results
61 |     
62 |     def store_relationship(self, source: str, target: str, rel_type: str, strength: float):
63 |         cursor = self.sqlite_conn.cursor()
64 |         cursor.execute(
65 |             "INSERT INTO relationships VALUES (?, ?, ?, ?)",
66 |             (source, target, rel_type, strength)
67 |         )
68 |         self.sqlite_conn.commit()
69 |     
70 |     def get_relationships(self, agent_id: str) -> List[Dict]:
71 |         cursor = self.sqlite_conn.cursor()
72 |         cursor.execute(
73 |             "SELECT * FROM relationships WHERE source_agent = ?",
74 |             (agent_id,)
75 |         )
76 |         return [{"target": r[1], "type": r[2], "strength": r[3]} for r in cursor.fetchall()]
```
