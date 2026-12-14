from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware   # your new line
from google import genai

load_dotenv()
client = genai.Client()
app = FastAPI()

app.add_middleware(                                   # goes below app = FastAPI()
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
def analyze(text: str):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite", contents=text
        )
        return {"result": response.text}
    except Exception as error:
        print(error)
        raise HTTPException(
            status_code=503,
            detail="AI is unavailable right now. Please try again."
        )