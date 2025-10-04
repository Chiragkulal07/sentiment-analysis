from fastapi import FastAPI
from pydantic import BaseModel
from backend.promptclass.promptclass import PromptEngineeringMenu

app = FastAPI()
engine=PromptEngineeringMenu("AIzaSyCwBz0b_O2BKO448S1YOwNsWJ-NZL-vJ38")

class text(BaseModel):
    text:str

@app.get("/")
def home():
    return {"message": "Welcome to Sentiment Analysis API!"}

@app.post("/sentiment")
def analyze_sentiment(input:text):
    text=input.text
    result = engine.run_comparison("sentiment_analysis", text)
    return {"message": "you are in sentiment page", "zero_shot": result["zero_shot"], "few_shot": result["few_shot"]}


@app.post("/email")
def email(input:text):
    text=input.text
    result = engine.run_comparison("email_generation", text)
    return {"message": "you are in email page", "zero_shot": result["zero_shot"], "few_shot": result["few_shot"]}

app.post("/resume")
def resume(input:text):
    text=input.text
    result = engine.run_comparison("resume_generation", text)
    return {"message": "you are in resume page", "zero_shot": result["zero_shot"], "few_shot": result["few_shot"]}