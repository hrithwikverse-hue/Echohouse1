import { useState } from 'react'
import { motion, AnimatePresence } from 'framer-motion'

interface Agent {
  id: string
  name: string
  role: string
  personality: Record<string, any>
  emotional_state: Record<string, number>
}

interface Message {
  agent_id: string
  content: string
  timestamp: string
  emotional_weight: number
}

interface Simulation {
  problem_id: string
  messages: Message[]
  round_number: number
}

function App() {
  const [problemId, setProblemId] = useState('')
  const [agents, setAgents] = useState<Agent[]>([])
  const [simulation, setSimulation] =
    useState<Simulation | null>(null)
  const [isRunning, setIsRunning] = useState(false)
  const [inputValue, setInputValue] = useState('')

  const createProblem = async () => {
    const res = await fetch('/api/problems', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ description: inputValue })
    })
    const data = await res.json()
    setProblemId(data.problem_id)
  }

  const addAgent = async () => {
    const newAgent = {
      id: `agent-${Date.now()}`,
      name: 'New Agent',
      role: 'Advisor',
      personality: { analytical: 0.8, empathetic: 0.5 },
      emotional_state: { valence: 0.5 },
      goals: ['Help solve the problem'],
      biases: [],
      memories: [],
      relationships: {}
    }
    await fetch(`/api/problems/${problemId}/agents`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(newAgent)
    })
    setAgents([...agents, newAgent])
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      <div className="container mx-auto p-4">
        <header className="text-center mb-8">
          <h1 className="text-5xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-purple-400">
            ECHOHOUSE
          </h1>
          <p className="text-slate-400 mt-2">Multiple AI minds. One human problem.</p>
        </header>

        {!problemId ? (
          <div className="max-w-2xl mx-auto">
            <textarea
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              placeholder="Describe your problem..."
              className="w-full h-32 bg-slate-800/50 border border-slate-700 rounded-lg p-4 text-white placeholder-slate-500 resize-none"
            />
            <button
              onClick={createProblem}
              className="w-full mt-4 py-3 bg-gradient-to-r from-cyan-500 to-purple-500 rounded-lg font-semibold hover:opacity-90 transition-opacity"
            >
              Create Decision Society
            </button>
          </div>
        ) : (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <div className="lg:col-span-1">
              <div className="bg-slate-800/30 rounded-lg p-4">
                <h2 className="text-xl font-semibold mb-4 text-cyan-400">Agents</h2>
                <button
                  onClick={addAgent}
                  className="w-full py-2 mb-4 bg-purple-600/50 rounded hover:bg-purple-600/70"
                >
                  + Add Agent
                </button>
                <div className="space-y-2">
                  {agents.map(agent => (
                    <motion.div
                      key={agent.id}
                      className="p-3 bg-slate-700/50 rounded-lg"
                      initial={{ opacity: 0, x: -20 }}
                      animate={{ opacity: 1, x: 0 }}
                    >
                      <h3 className="font-medium text-white">{agent.role}</h3>
                      <p className="text-sm text-slate-400">Emotion: {(agent.emotional_state?.valence * 100).toFixed(0)}%</p>
                    </motion.div>
                  ))}
                </div>
              </div>
            </div>

            <div className="lg:col-span-2">
              <div className="bg-slate-800/30 rounded-lg p-4 h-96 overflow-y-auto">
                <AnimatePresence>
                  {simulation?.messages.map((msg, i) => (
                    <motion.div
                      key={i}
                      className="mb-4 p-3 bg-slate-700/30 rounded-lg"
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                    >
                      <p className="text-white">{msg.content}</p>
                      <div className="text-xs text-slate-500 mt-1">
                        Emotional weight: {(msg.emotional_weight * 100).toFixed(0)}%
                      </div>
                    </motion.div>
                  ))}
                </AnimatePresence>
              </div>
              <button
                onClick={async () => {

                  setIsRunning(true)

                  const res = await fetch(
                    `/api/debate/${problemId}/run`,
                    {
                      method: 'POST'
                    }
                  )

                  const data = await res.json()

                  setSimulation({
                    problem_id: problemId,
                    messages: data.messages,
                    round_number: 0
                  })

                  setIsRunning(false)
                }}
                className={`mt-4 w-full py-3 rounded-lg font-semibold transition-all ${isRunning
                  ? 'bg-red-600 hover:bg-red-700'
                  : 'bg-green-600 hover:bg-green-700'
                  }`}
              >
                {isRunning ? 'Stop Debate' : 'Start Debate'}
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default App