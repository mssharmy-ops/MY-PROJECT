from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
class Task(BaseModel):
    task: str

@app.post("/task")
def execute_task(data: Task):

    return {
        "input": data.task,
        "output": "Agentic AI can plan, make decisions, use tools and execute tasks."
    }

@app.get("/")
def home():
    return {"message": "Agentic AI API is running"}