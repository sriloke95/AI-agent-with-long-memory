#!/usr/bin/env python3
import sys
import os
from pathlib import Path

project_root = Path(__file__).parent.parent.resolve()
sys.path.insert(0, str(project_root))

print("🔄 Loading FREE LOCAL AI Agent (Ollama)...")

try:
    from src.agent.core import AIAgent
    print("✅ Agent loaded with Ollama support!")
except Exception as e:
    print(f"❌ Error: {e}")
    exit(1)

def main():
    print("\n🤖 FREE AI Agent - No OpenAI Quota!")
    print("="*60)
    
    agent = AIAgent()
    
    while True:
        user_input = input("\nYou: ").strip()
        if not user_input: continue
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye! Memories saved!")
            break
        
        print("🤔 Agent thinking...")
        try:
            response = agent.chat(user_input)
            print(f"\n🤖 Agent: {response}")
        except Exception as e:
            print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()