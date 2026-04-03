from src.agent.llm import LLMClient
from src.memory.conversation import ConversationMemory
from src.memory.embedding import EmbeddingGenerator
from src.memory.vector_store import VectorMemoryStore
from config.settings import settings
from src.utils.logger import setup_logger
from typing import Dict, List, Any

logger = setup_logger(__name__)

class AIAgent:
    def __init__(self):
        # Initialize memory components
        self.embedding_gen = EmbeddingGenerator(settings.embedding_model)
        self.vector_store = VectorMemoryStore(settings.chroma_persistent_path)
        self.conversation_memory = ConversationMemory(self.vector_store)
        self.llm = LLMClient()
        
        logger.info("AI Agent initialized with long-term memory")
    
    def chat(self, user_message: str) -> str:
        """Main chat interface"""
        # Get relevant context from memory
        context = self.conversation_memory.get_context(user_message)
        
        # Store user message
        self.conversation_memory.add_conversation_turn(
            "user", user_message, {"session": "current"}
        )
        
        # Generate AI response
        ai_response = self.llm.generate_response(
            messages=[{"role": "user", "content": user_message}],
            context=context
        )
        
        # Store AI response
        self.conversation_memory.add_conversation_turn(
            "assistant", ai_response, {"session": "current"}
        )
        
        logger.info("Generated response for user query")
        return ai_response
    
    def summarize_memories(self) -> str:
        """Get summary of all memories"""
        recent_memories = self.vector_store.search_memories("summary", 10)
        return f"You have {len(recent_memories)} key memories stored."
