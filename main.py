from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import json
from datetime import datetime
from pathlib import Path

app = FastAPI(title="Kavi Priya J — Portfolio")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

MESSAGES_FILE = Path("messages.json")

class ContactMessage(BaseModel):
    name: str
    email: str
    message: str

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")
@app.post("/api/contact")
async def submit_contact(data: ContactMessage):
    entry = {
        "name": data.name,
        "email": data.email,
        "message": data.message,
        "timestamp": datetime.now().isoformat()
    }
    messages = []
    if MESSAGES_FILE.exists():
        try:
            messages = json.loads(MESSAGES_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            messages = []
    messages.append(entry)
    MESSAGES_FILE.write_text(json.dumps(messages, indent=2), encoding="utf-8")
    return JSONResponse({"status": "success", "message": "Thank you! Your message has been received."})