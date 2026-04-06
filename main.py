from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ✅ CORS FIX (IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data model
class Interaction(BaseModel):
    name: str
    notes: str

# Temporary storage
data = []

# Home route
@app.get("/")
def home():
    return {"message": "API is working"}

# Save interaction
@app.post("/log")
def log_interaction(item: Interaction):
    data.append(item)
    return {"message": "Interaction saved", "data": item}

# Get all data
@app.get("/get")
def get_data():
    return data

# AI Response
@app.post("/ai")
def ai_response(item: Interaction):
    text = item.notes.lower()

    if "sad" in text:
        reply = "I'm here for you. Stay strong ❤️"
    elif "happy" in text:
        reply = "That's great to hear! 😊"
    elif "angry" in text:
        reply = "Take a deep breath. It will be okay 💙"
    else:
        reply = "Thanks for sharing!"

    return {"response": reply}