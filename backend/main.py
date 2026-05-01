from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from agent.graph import app as graph_app
from agent.memory import get_all_data  # IMPORT THIS

app = FastAPI()

# CORS (required for React frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (fine for assignment)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check
@app.get("/")
def home():
    return {"message": "Backend running"}

# AI endpoint
@app.post("/chat")
def chat(payload: dict):
    user_input = payload.get("message", "")

    if not user_input:
        return {"error": "Message is required"}

    try:
        result = graph_app.invoke({
            "user_input": user_input,
            "intent": "",
            "data": {},
            "response": {}
        })

        return result.get("response", {})

    except Exception as e:
        return {"error": str(e)}

# NEW: History API (VERY IMPORTANT)
@app.get("/interactions")
def get_all_interactions():
    return get_all_data()
