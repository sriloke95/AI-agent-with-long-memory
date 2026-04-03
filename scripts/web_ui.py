
#!/usr/bin/env pytho
#!/usr/bin/env python3
import sys
import os
from pathlib import Path
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import uvicorn


# Fix paths
project_root = Path(__file__).parent.parent.resolve()
sys.path.insert(0, str(project_root))

from src.agent.core import AIAgent

app = FastAPI(title="🤖 AI Agent with Memory")
agent = AIAgent()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def get_ui():
    return """
<!DOCTYPE html>
<html>
<head>
    <title>🤖 AI Agent UI</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }

        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg,#667eea,#764ba2);
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .chat-container {
            background: white;
            width: 90%;
            max-width: 850px;
            height: 85vh;
            border-radius: 20px;
            display: flex;
            flex-direction: column;
            overflow: hidden;
            box-shadow: 0 20px 40px rgba(0,0,0,0.2);
        }

        .chat-header {
            padding: 15px;
            background: linear-gradient(135deg,#667eea,#764ba2);
            color: white;
            text-align: center;
        }

        .controls {
            display: flex;
            justify-content: center;
            gap: 10px;
            margin-top: 10px;
        }

        button {
            padding: 8px 15px;
            border: none;
            border-radius: 20px;
            cursor: pointer;
            font-weight: bold;
        }

        .connect { background: #4caf50; color: white; }
        .disconnect { background: #f44336; color: white; }

        .status {
            margin-top: 5px;
            font-size: 14px;
        }

        .chat-messages {
            flex: 1;
            padding: 15px;
            overflow-y: auto;
            background: #f4f6f9;
        }

        .message {
            margin-bottom: 10px;
            display: flex;
        }

        .user { justify-content: flex-end; }
        .ai { justify-content: flex-start; }

        .bubble {
            padding: 10px 15px;
            border-radius: 15px;
            max-width: 70%;
        }

        .user .bubble {
            background: #667eea;
            color: white;
        }

        .ai .bubble {
            background: white;
            border: 1px solid #ddd;
        }

        .chat-input {
            padding: 15px;
            border-top: 1px solid #ddd;
        }

        input {
            width: 100%;
            padding: 12px;
            border-radius: 20px;
            border: 1px solid #ccc;
            outline: none;
        }

        input:disabled {
            background: #eee;
        }
    </style>
</head>
<body>

<div class="chat-container">
    <div class="chat-header">
        <h2>🤖 AI Agent</h2>
        <div class="controls">
            <button class="connect" onclick="connectWS()">Connect</button>
            <button class="disconnect" onclick="disconnectWS()">Disconnect</button>
        </div>
        <div id="status" class="status">Disconnected 🔴</div>
    </div>

    <div id="messages" class="chat-messages"></div>

    <div class="chat-input">
        <input id="input" type="text" placeholder="Type message..." disabled />
    </div>
</div>

<script>
    let ws = null;

    const status = document.getElementById("status");
    const input = document.getElementById("input");
    const messages = document.getElementById("messages");

    function connectWS() {
        if (ws && ws.readyState === WebSocket.OPEN) return;

        ws = new WebSocket("ws://localhost:8000/ws");

        ws.onopen = () => {
            status.textContent = "Connected 🟢";
            input.disabled = false;
            addSystemMessage("Connected to AI agent");
        };

        ws.onclose = () => {
            status.textContent = "Disconnected 🔴";
            input.disabled = true;
            addSystemMessage("Disconnected from AI agent");
        };

        ws.onmessage = (event) => {
            const data = JSON.parse(event.data);

            if (data.status === "thinking") {
                status.textContent = "AI thinking 🤔...";
                return;
            }

            if (data.response) {
                addMessage(data.response, "ai");
                status.textContent = "Connected 🟢 | Memories: " + (data.memories || 0);
            }
        };
    }

    function disconnectWS() {
        if (ws) {
            ws.close();
        }
    }

    input.addEventListener("keypress", function(e) {
        if (e.key === "Enter") {
            const msg = input.value.trim();
            if (!msg || !ws) return;

            addMessage(msg, "user");
            ws.send(msg);
            input.value = "";
        }
    });

    function addMessage(text, sender) {
        const div = document.createElement("div");
        div.className = "message " + sender;

        const bubble = document.createElement("div");
        bubble.className = "bubble";
        bubble.innerHTML = text.replace(/\\n/g, "<br>");

        div.appendChild(bubble);
        messages.appendChild(div);
        messages.scrollTop = messages.scrollHeight;
    }

    function addSystemMessage(text) {
        const div = document.createElement("div");
        div.style.textAlign = "center";
        div.style.fontSize = "12px";
        div.style.margin = "10px";
        div.style.color = "#666";
        div.textContent = text;

        messages.appendChild(div);
        messages.scrollTop = messages.scrollHeight;
    }
</script>

</body>
</html>
    """

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            msg = data
            print(f"User: {msg}")
            
            status = {
                "status": "thinking",
                "memories": len(agent.conversation_memory.session_history)
            }
            await websocket.send_json(status)
            
            response = agent.chat(msg)
            
            await websocket.send_json({
                "response": response,
                "memories": len(agent.conversation_memory.session_history)
            })
    except WebSocketDisconnect:
        print("Client disconnected")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
