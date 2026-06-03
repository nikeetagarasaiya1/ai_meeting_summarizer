from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai
import os

app = FastAPI()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-1.5-flash")

class MeetingRequest(BaseModel):
    notes: str

@app.post("/")
async def summarize(data: MeetingRequest):

    prompt = f"""
    Summarize this meeting.

    Provide:
    1. Summary
    2. Key Points
    3. Action Items

    Meeting Notes:
    {data.notes}
    """

    response = model.generate_content(prompt)

    return {
        "summary": response.text
    }