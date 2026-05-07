from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
import httpx

app = FastAPI()

app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
templates = Jinja2Templates(directory="frontend/templates")

@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/job-screener")
async def job_screener_page(request: Request):
    return templates.TemplateResponse(request=request, name="job_screener.html")

@app.post("/api/job-screener/match")
async def job_screener_match(request: Request):
    body = await request.json()
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://127.0.0.1:8001/match",
            params={
                "resume_text": body["resume_text"],
                "job_text": body["job_text"]
            }
        )
    return response.json()