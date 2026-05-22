import chromadb
import sqlite3
import uuid
from typing import List, Dict, Any
import json

class MemoryEngine:
    def __init__(self, db_path: str = "./memory"):
        self.chroma_client = chromadb.PersistentClient(path=f"{db_path}/chroma")
        self.sqlite_conn = sqlite3.connect(f"{db_path}/memory.db", check_same_thread=False)
        self.collection = self.chroma_client.create_collection(
            name="agent_memories",
            metadata={"type": "conversational"}
        )
        self._init_sqlite()
    
    def _init_sqlite(self):
        cursor = self.sqlite_conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS memories (
                id TEXT PRIMARY KEY,
                agent_id TEXT,
                content TEXT,
                emotional_weight REAL,
                timestamp REAL,
                tags TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS relationships (
                source_agent TEXT,
                target_agent TEXT,
                relationship_type TEXT,
                strength REAL
            )
        ''')
        self.sqlite_conn.commit()
    
    def store_memory(self, agent_id: str, content: str, emotional_weight: float, tags: List[str] = None):
        mem_id = str(uuid.uuid4())
        self.collection.add(
            ids=[mem_id],
            documents=[content],
            metadatas=[{"agent_id": agent_id, "emotional_weight": emotional_weight}]
        )
        cursor = self.sqlite_conn.cursor()
        cursor.execute(
            "INSERT INTO memories VALUES (?, ?, ?, ?, ?, ?)",
            (mem_id, agent_id, content, emotional_weight, 0, json.dumps(tags or []))
        )
        self.sqlite_conn.commit()
        return mem_id
    
    def retrieve_memories(self, agent_id: str, query: str, n_results: int = 5) -> List[Dict]:
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results,
            where={"agent_id": agent_id}
        )
        return results
    
    def store_relationship(self, source: str, target: str, rel_type: str, strength: float):
        cursor = self.sqlite_conn.cursor()
        cursor.execute(
            "INSERT INTO relationships VALUES (?, ?, ?, ?)",
            (source, target, rel_type, strength)
        )
        self.sqlite_conn.commit()
    
    def get_relationships(self, agent_id: str) -> List[Dict]:
        cursor = self.sqlite_conn.cursor()
        cursor.execute(
            "SELECT * FROM relationships WHERE source_agent = ?",
            (agent_id,)
        )
        return [{"target": r[1], "type": r[2], "strength": r[3]} for r in cursor.fetchall()]