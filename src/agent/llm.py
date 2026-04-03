import os
from ollama import Client
from typing import List, Dict
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class LLMClient:
    def __init__(self):
        self.client = Client(host='http://localhost:11434')
        logger.info("Ollama client initialized")
    
    def generate_response(self, messages, context=None, model="qwen2:0.5b") -> str:
        """Generate response using Ollama (FREE!)"""
        
        # Build context from memory
        context_text = ""
        if context:
            context_text = "\n".join([
                f"Memory: {item.get('content', '')[:150]}"
                for item in context[:3]
            ])
        
        user_message = messages[0]['content']
        full_prompt = f"""You are a helpful AI agent with long-term memory.

Previous context from memory:
{context_text}

User: {user_message}

Assistant:"""
        
        try:
            response = self.client.generate(
                model=model,
                prompt=full_prompt,
                options={'temperature': 0.7, 'num_predict': 500}
            )
            logger.info("Ollama response generated")
            return response['response'].strip()
        except Exception as e:
            logger.error(f"Ollama error: {e}")
            return "Sorry, I'm having trouble responding right now."