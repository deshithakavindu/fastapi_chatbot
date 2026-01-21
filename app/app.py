from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY missing from environment variables")

genai.configure(api_key=api_key)

model = genai.GenerativeModel('gemini-2.5-flash')

app = FastAPI()

class QuestionRequest(BaseModel):
    question: str



@app.get("/ask")
def ask_gemini(question: str):
    """
    Query parameter based endpoint
    Example: /ask?question=What is Python?
    """
    if not question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    
    try:
        response = model.generate_content(question)
        return {
            "question": question,
            "answer": response.text
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating response: {str(e)}")

@app.post("/ask")
def ask_gemini_post(request: QuestionRequest):
    """
    POST endpoint for asking questions
    Example body: {"question": "What is Python?"}
    """
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    
    try:
        response = model.generate_content(request.question)
        return {
            "question": request.question,
            "answer": response.text
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating response: {str(e)}")