import os
import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from inference import ask_ai_agent 

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def index():
    return """
    <html>
        <head>
            <title>Jay Jagannath Rental Service</title>
            <style>
                body { font-family: 'Segoe UI', sans-serif; background: #0f172a; color: white; text-align: center; padding: 40px; }
                #chat-window { height: 350px; overflow-y: auto; background: #1e293b; padding: 20px; border-radius: 12px; margin: 20px auto; width: 80%; text-align: left; border: 1px solid #334155; }
                .request { color: #94a3b8; margin: 10px 0; }
                .system { color: #38bdf8; margin: 10px 0; font-weight: bold; }
                input { padding: 12px; width: 60%; border-radius: 8px; border: 1px solid #334155; background: #0f172a; color: white; }
                button { padding: 12px 24px; background: #38bdf8; color: #0f172a; border-radius: 8px; cursor: pointer; border: none; font-weight: bold; margin-left: 10px; }
                button:hover { background: #0ea5e9; }
            </style>
        </head>
        <body>
            <h1 style='color: #38bdf8;'>Jay Jagannath Machinery Rental 🚀</h1>
            <div id='chat-window'>
                <p class='system'>System: Jay Jagannath! Ready for orders</p>
            </div>
            <input id='user-input' placeholder='Type rental or dispute details...'>
            <button onclick='send()'>PROCESS ORDER</button>
            <script>
                async function send() {
                    let inp = document.getElementById('user-input');
                    let log = document.getElementById('chat-window');
                    let msg = inp.value;
                    if(!msg) return;
                    
                    log.innerHTML += `<div class='request'><b>Request:</b> ${msg}</div>`;
                    inp.value = "";
                    
                    try {
                        const res = await fetch('/api/query?msg=' + encodeURIComponent(msg));
                        const data = await res.json();
                        // Display the response directly
                        log.innerHTML += `<div class='system'><b>System:</b> ${data.output}</div>`;
                    } catch (e) {
                        log.innerHTML += `<div class='system' style='color: #ef4444;'><b>Error:</b> Could not reach AI Agent.</div>`;
                    }
                    log.scrollTop = log.scrollHeight;
                }
            </script>
        </body>
    </html>
    """

@app.get("/api/query")
async def api_query(msg: str):
    # This links to your 1.00 score logic in inference.py
    response = ask_ai_agent(msg)
    return {"output": response}

if __name__ == "__main__":
    # Standard Hugging Face Port
    uvicorn.run(app, host="0.0.0.0", port=7860)