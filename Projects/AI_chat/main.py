import os
from dotenv import load_dotenv
from google import genai
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

# 1. Load environment variables with override=False so Render's environment variables take precedence over local .env
load_dotenv(override=False)

app = FastAPI(title="AI Chat API", version="1.0.0")

# 2. Configure CORS with specific origins (no wildcard with allow_credentials=True)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://mohamed-5ayed.github.io",
        "http://127.0.0.1:5500",
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Health check endpoint returning fast 200 OK
@app.get("/")
def health_check():
    return {"status": "ok", "message": "Marhaba python"}

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("لم يتم العثور على GEMINI_API_KEY في البيئة أو ملف .env")

client = genai.Client(api_key=GEMINI_API_KEY)

system_prompt = """
You are my assistant. You are responsible to reply to questions about my career. 
You have my cv here. Use it to reply.
And Answer at max 10 words
"""

model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# 4. Chat endpoint with prompt validation, error handling, and matching google-genai SDK signature
@app.get("/chat")
def chat(user_prompt: str):
    if not user_prompt or not user_prompt.strip():
        raise HTTPException(status_code=400, detail="user_prompt cannot be empty")
    
    try:
        interaction = client.interactions.create(
            model=model_name,
            system_instruction=system_prompt,
            input=user_prompt.strip()
        )
        return interaction.output_text
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Gemini API error: {str(e)}")
