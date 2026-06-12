from fastapi import FastAPI
from pydantic import BaseModel
from db import SessionLocal
from models import AgentLog
from agent.graph import graph

app = FastAPI(
    title="AI Refund Agent"
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "message": "AI Refund Agent Running"
    }

@app.post("/chat")
def chat(request: ChatRequest):
    state = {
        "user_query": request.message,
        "order_id": 0,
        "customer_data": {},
        "order_data": {},
        "decision": "",
        "reason": "",
        "ai_response": "",
        "logs": []
    }
    result = graph.invoke(state)
    return {
        "decision": result["decision"],
        "reason": result["reason"],
        "ai_response": result["ai_response"],
        "logs": result["logs"],
        "customer": result["customer_data"],
        "order": result["order_data"]
    }

@app.get("/logs")
def get_logs():
    db = SessionLocal()
    logs = db.query(
        AgentLog
    ).all()
    return [
        {
            "id": log.id,
            "order_id": log.order_id,
            "step": log.step,
            "message": log.message
        }
        for log in logs
    ]