import pytest
from src.memory.vector_store import VectorMemoryStore
from src.agent.core import AIAgent

def test_vector_store():
    store = VectorMemoryStore("./data/test_embeddings")
    store.add_memory("Test memory content")
    results = store.search_memories("test")
    assert len(results) > 0

def test_agent_memory():
    agent = AIAgent()
    response = agent.chat("Hello, remember this conversation")
    assert len(response) > 0
