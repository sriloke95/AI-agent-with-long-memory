# Local chat with long-term memory

Retrieve relevant messages from earlier conversations to give a local chatbot context.

## Features

- Chat from the terminal or a browser.
- Search earlier messages by semantic similarity using ChromaDB.
- Reuse saved conversations across sessions with a local Ollama model.

## Tech stack

Python, Ollama, ChromaDB

## Local setup

Install Python, Git and Ollama. Start Ollama and use `ollama pull <model-name>` with the model configured in the agent. In PowerShell run

~~~powershell
git clone https://github.com/sriloke95/AI-agent-with-long-memory.git
cd AI-agent-with-long-memory
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/run_agent_fixed.py
~~~

For browser chat, run **python scripts/web_ui.py** in the activated environment and visit [localhost:8000](http://localhost:8000).

## Try it

Tell the agent a fictional preference, such as “My favorite hiking snack is dried mango.” Restart the chat and ask “What snack should I pack for a hike?” Check whether the reply uses the earlier message. Use sample data because messages are stored locally.

## Screenshots

<!-- ![Chat recalling a fictional preference](docs/preview.png) -->
