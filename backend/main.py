
from fastapi import FastAPI
from pydantic import BaseModel

from backend.llm import generate_response
from backend.prompts import (
    RESUME_ANALYSIS_PROMPT,
    QUESTION_GENERATION_PROMPT,
    ANSWER_EVALUATION_PROMPT
)

app = FastAPI(
    title="AI Interview Coach",
    description="AI-powered interview preparation platform",
    version="1.0"
)


class ResumeRequest(BaseModel):
    resume_text: str


class QuestionRequest(BaseModel):
    skills: str
    level: str
    role: str
    number: int = 5


class AnswerRequest(BaseModel):
    question: str
    answer: str


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Interview Coach!",
        "status": "Running"
    }


@app.post("/analyze-resume")
def analyze_resume(data: ResumeRequest):
    prompt = RESUME_ANALYSIS_PROMPT.format(
        resume_text=data.resume_text
    )

    result = generate_response(prompt)

    return {"analysis": result}


@app.post("/generate-questions")
def generate_questions(data: QuestionRequest):
    prompt = QUESTION_GENERATION_PROMPT.format(
        skills=data.skills,
        level=data.level,
        role=data.role,
        number=data.number
    )

    result = generate_response(prompt)

    return {"questions": result}


@app.post("/evaluate-answer")
def evaluate_answer(data: AnswerRequest):
    prompt = ANSWER_EVALUATION_PROMPT.format(
        question=data.question,
        answer=data.answer
    )

    result = generate_response(prompt)

    return {"evaluation": result}
