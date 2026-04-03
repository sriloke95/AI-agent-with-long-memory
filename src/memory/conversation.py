from typing import List, Dict
from src.memory.vector_store import VectorMemoryStore
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class ConversationMemory:
    def __init__(self, vector_store: VectorMemoryStore):
        self.vector_store = vector_store
        self.session_history = []
        self.max_history = 20
    
    def add_conversation_turn(self, role: str, content: str, metadata: Dict = None):
        """Add conversation turn to memory"""
        full_content = f"{role}: {content}"
        
        # Add to vector store (long-term memory)
        self.vector_store.add_memory(full_content, metadata)
        
        # Add to session history (short-term memory)
        self.session_history.append({
            "role": role,
            "content": content,
            "timestamp": metadata.get("timestamp", "")
        })
        
        # Keep only recent history
        if len(self.session_history) > self.max_history:
            self.session_history = self.session_history[-self.max_history:]
    
    def get_context(self, query: str, n_memories: int = 5) -> List[Dict]:
        """Get relevant context from long-term memory + recent history"""
        # Search long-term memory
        long_term_memories = self.vector_store.search_memories(query, n_memories)
        
        # Combine with recent history
        context = self.session_history[-5:] + long_term_memories[:3]
        
        logger.info(f"Retrieved {len(context)} context items for query")
        return context
