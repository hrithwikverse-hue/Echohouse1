from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import asyncio
import uuid
from agents.debate_engine import DebateEngine, LocalLLMAgent
from agents.agent import AgentPersonality
from datetime import datetime

app = FastAPI(title="ECHOHOUSE - AI Decision Society")

class Agent(BaseModel):
    id: str
    name: str
    role: str
    personality: Dict[str, Any]
    emotional_state: Dict[str, float]
    goals: List[str]
    biases: List[str]
    memories: List[str] = []
    relationships: Dict[str, str] = {}

class Problem(BaseModel):
    id: str
    description: str
    agents: List[Agent]
    created_at: datetime

class DebateMessage(BaseModel):
    agent_id: str
    content: str
    timestamp: datetime
    emotional_weight: float
    references: List[str] = []

class SimulationState(BaseModel):
    problem_id: str
    messages: List[DebateMessage]
    current_speaker: Optional[str] = None
    round_number: int = 0
    consensus: Optional[str] = None

class CreateProblemRequest(BaseModel):
    description: str

problems_db: Dict[str, Problem] = {}
simulations_db: Dict[str, SimulationState] = {}

@app.post("/problems")
async def create_problem(
    request: CreateProblemRequest
):
    problem_id = str(uuid.uuid4())
    problem = Problem(
        id=problem_id,
        description=request.description,
        agents=[],
        created_at=datetime.now()
    )
    problems_db[problem_id] = problem
    return {"problem_id": problem_id}

@app.post("/problems/{problem_id}/agents")
async def add_agent(problem_id: str, agent: Agent):
    if problem_id not in problems_db:
        raise HTTPException(status_code=404, detail="Problem not found")
    problems_db[problem_id].agents.append(agent)
    return {"status": "agent added"}

@app.get("/problems/{problem_id}")
async def get_problem(problem_id: str):
    if problem_id not in problems_db:
        raise HTTPException(status_code=404, detail="Problem not found")
    return problems_db[problem_id]

@app.post("/debate/{problem_id}/start")
async def start_debate(problem_id: str):
    if problem_id not in problems_db:
        raise HTTPException(status_code=404, detail="Problem not found")
    simulation = SimulationState(problem_id=problem_id, messages=[], round_number=0)
    simulations_db[problem_id] = simulation
    return {"status": "debate started"}

@app.post("/debate/{problem_id}/run")
async def run_debate(problem_id: str):

    if problem_id not in problems_db:
        raise HTTPException(
            status_code=404,
            detail="Problem not found"
        )

    problem = problems_db[problem_id]

    llm_agents = []

    for agent in problem.agents:

        personality = AgentPersonality(
            name=agent.name,
            role=agent.role,
            traits=agent.personality,
            communication_style="emotional",
            emotional_tendencies={}
        )

        llm_agent = LocalLLMAgent(
            personality=personality,
            model="llama3"
        )

        llm_agents.append(llm_agent)

    engine = DebateEngine(llm_agents)

    messages = await engine.run_simulation(
        problem.description,
        max_rounds=3
    )

    return {
        "status": "completed",
        "messages": messages
    }