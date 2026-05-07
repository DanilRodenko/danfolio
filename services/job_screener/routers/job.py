import httpx
from fastapi import APIRouter

router = APIRouter()


def parse_text_jina(url: str) -> str:
    jina_url = f"https://r.jina.ai/{url}"
    headers = {
        "X-Return-Format": "text",
        "X-With-Links-Summary": "true"
    }
    response = httpx.get(jina_url, headers=headers, timeout=30.0)
    return response.text


@router.get("/parse-job")
async def parse_job(url: str):
    text = parse_text_jina(url)
    return {"text": text}