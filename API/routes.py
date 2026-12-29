from fastapi import FastAPI
from Generation.llm import generate_answer
from pydantic import BaseModel
app=FastAPI()

class Question(BaseModel):
    question: str

@app.get("/")

def welcome_message():
    return{
        "message":"Welcome to the FastAPI!"
    }
@app.post("/ask")

def create_question(question: Question):
    question=question.question
    greetings=["hello","hi","hey","good morning","good afternoon","good evening"]

    if question.lower() in greetings:
        return{
            "answer":"Hello! How can I help you with personal finance today?",
            "sources":{}
        }
    answer,datas=generate_answer(question)

    return {
        "answer":answer,
        "sources":datas
    }



