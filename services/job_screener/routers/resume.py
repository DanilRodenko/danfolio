from fastapi import APIRouter, UploadFile, File
import fitz

router = APIRouter()
@router.post("/parse_cv")
async def parse_cv(file: UploadFile = File(...)):
    content = await file.read()
    doc = fitz.open(stream=content, filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return {"text" : text}
