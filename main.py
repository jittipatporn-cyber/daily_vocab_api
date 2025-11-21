from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# -------------------------
#   CORS — ให้ Next.js เรียกได้
# -------------------------
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],   # <<< สำคัญ! เพื่อรองรับ OPTIONS
    allow_headers=["*"],
)

# -------------------------
#   Request Body
# -------------------------
class SentenceRequest(BaseModel):
    word_id: int
    sentence: str

# -------------------------
#   API Validate Sentence
# -------------------------
@app.post("/api/validate-sentence")
def validate_sentence(data: SentenceRequest):
    # MOCK response (ทดสอบก่อน)
    return {
        "score": 74,
        "level": "Intermediate",
        "suggestion": "Good job! Just a minor correction needed.",
        "corrected_sentence": data.sentence
    }
