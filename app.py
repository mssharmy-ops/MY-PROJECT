
from fastapi import FastAPI
from pydantic import BaseModel
import requests

# Step 1: Create FastAPI application
app = FastAPI(title="AI Agent API")

# Step 2: Define user input
class AgentRequest(BaseModel):
    question: str
    role: str = "AI Assistant"

# Step 3: Create AI Agent API endpoint
@app.post("/ask-agent")
def ask_agent(request: AgentRequest):

    # Get user question
    user_question = request.question

    # Get dynamic role
    agent_role = request.role

    # Step 4: Create dynamic prompt
    prompt = f"""
    You are a helpful {agent_role}.
    Answer the following question clearly:

    {user_question}
    """

    # Step 5: Connect with Ollama
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    # Step 6: Get AI response
    ai_answer = response.json()["response"]

    # Step 7: Return JSON response
    return {
        "question": user_question,
        "role": agent_role,
        "answer": ai_answer
    }

# Step 8: Create home endpoint
@app.get("/")
def home():
    return {"message": "AI Agent API is running"}
