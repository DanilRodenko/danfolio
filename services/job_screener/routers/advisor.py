import os
from groq import Groq
from fastapi import APIRouter

from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
router = APIRouter()

@router.post("/advisor")
def advisor(cv_text: str, job_text:str):
    system_prompt = (
        "You are an expert Career Advisor and Tech Recruiter. "
        "Your task is to analyze the gap between a candidate's resume and a job vacancy. "
        "Be concise, professional, and act as a mentor. "
        "Focus on: missing hard skills, experience gaps, and specific keywords the resume lacks."
    )

    user_content = (
        f"Analyze the following data:\n\n"
        f"RESUME TEXT:\n{cv_text}\n\n"
        f"JOB VACANCY:\n{job_text}\n\n"
        f"Provide a structured response in English:\n"
        f"1. **Gaps**: Which hard skills or tools are missing?\n"
        f"2. **Experience**: Does the candidate lack specific industry experience?\n"
        f"3. **Action Plan**: 2-3 specific steps to improve the resume for this exact role."
    )
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content}
        ],
        temperature=0.7,
        max_tokens=1024
    )
    return {"advice": response.choices[0].message.content}
