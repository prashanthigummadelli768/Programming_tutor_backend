from fastapi import FastAPI
from pydantic import BaseModel
from tutor import get_answer
app=FastAPI()
class Question(BaseModel):
    question:str
    language:str="Python"
    difficulty:str="Beginner"
@app.get("/")
def home():
    return {"message":"Programming Tutor API is Running"}
@app.post("/ask")
def ask(q:Question):
    return {"answer":get_answer(q.question,q.language,q.difficulty)}
