import os
import json
from fastapi import APIRouter, UploadFile, File
from PIL import Image
import pytesseract
import io
from groq import Groq
from dotenv import load_dotenv

from prompts import SYSTEM_PROMPT, RECEIPT_USER_PROMPT

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

router = APIRouter()

@router.post("/extract")
async def extract(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("RGB")
    text = pytesseract.image_to_string(image)
    system_prompt = SYSTEM_PROMPT
    user_content = RECEIPT_USER_PROMPT.format(text=text)

    response = client.chat.completions.create(
        model='llama-3.3-70b-versatile',
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content},
        ],
        temperature=0.1,
        max_tokens=1024,
        response_format={"type": "json_object"}
    )
    try:
        receipt_data = json.loads(response.choices[0].message.content)
        return receipt_data
    except json.JSONDecodeError:
        return {"error": "Failed to parse JSON from model response", "raw": response.choices[0].message.content}

