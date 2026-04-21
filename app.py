from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnswerInput(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Backend is running"}

@app.post("/analyze")
def analyze(data: AnswerInput):
    text = data.text.strip()
    word_count = len(text.split())

    if word_count < 20:
        level = "Poor"
        suggestion = "Write more details."
        summary = "Your answer is too short and needs more explanation."
    elif word_count < 50:
        level = "Average"
        suggestion = "Add examples."
        summary = "Your answer is okay, but it can be improved with more detail."
    else:
        level = "Good"
        suggestion = "Well done!"
        summary = "Your answer is detailed and well explained."

    return {
        "level": level,
        "suggestion": suggestion,
        "summary": summary,
        "word_count": word_count
    }
    