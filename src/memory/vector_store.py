import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any
from src.utils.logger import setup_logger
import uuid

logger = setup_logger(__name__)

class VectorMemoryStore:
    def __init__(self, persist_directory: str):
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(
            name="agent_memory",
            metadata={"hnsw:space": "cosine"}
        )
        self.logger = logger
    
    def add_memory(self, content: str, metadata: Dict[str, Any] = None):
        """Add new memory to vector store"""
        doc_id = str(uuid.uuid4())
        metadata = metadata or {}
        metadata["timestamp"] = str(uuid.uuid4())  # Simplified timestamp
        
        self.collection.add(
            documents=[content],
            metadatas=[metadata],
            ids=[doc_id]
        )
        self.logger.info(f"Added memory with ID: {doc_id}")
    
    def search_memories(self, query: str, n_results: int = 5) -> List[Dict]:
        """Search relevant memories"""
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        memories = []
        for i in range(len(results['documents'][0])):
            memories.append({
                'content': results['documents'][0][i],
                'metadata': results['metadatas'][0][i],
                'distance': results['distances'][0][i]
            })
        return memories
