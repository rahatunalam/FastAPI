from fastapi import FastAPI
from enum import Enum
import uvicorn

api = FastAPI()

class AIModel(str,Enum):
    gpt5 = "gpt-5.2"
    gemini = "gemini-3-pro"
    grok = "grok-4.1"
    mistral = "mistral-large-2.1-latest"

@api.get("/generate/{model_name}")
def run_ai(model_name: AIModel):
    return {"running": model_name}

uvicorn.run(api)
# after click on the link goto search bar and 
# write this http://127.0.0.1:8000/docs and hit enter 