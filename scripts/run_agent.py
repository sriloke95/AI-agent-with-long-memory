#!/usr/bin/env python
import os
from src.agent.core import AIAgent

agent = AIAgent()

def main():
    print("🤖 AI Agent with Long-term Memory (type 'quit' to exit)")
    print("==================================================")
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("Goodbye! 👋")
            break
        
        response = agent.chat(user_input)
        print(f"\n🤖 Agent: {response}")

if __name__ == "__main__":
    main()
