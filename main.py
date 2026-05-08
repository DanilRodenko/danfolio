from fastapi import FastAPI, UploadFile, File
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

# Job Scanner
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

@app.post("/api/job-screener/parse-cv")
async def job_screener_parse_cv(file: UploadFile = File(...)):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://127.0.0.1:8001/parse_cv",
            files={"file": (file.filename, await file.read(), file.content_type)}
        )
    return response.json()

@app.get("/api/job-screener/parse-job")
async def job_screener_parse_job(url: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "http://127.0.0.1:8001/parse-job",
            params={"url": url},
            timeout=30.0
        )
    return response.json()

@app.post("/api/job-screener/advise")
async def job_screener_advise(request: Request):
    body = await request.json()
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://127.0.0.1:8001/advisor",
            params={
                "cv_text": body["resume_text"],
                "job_text": body["job_text"]
            },
            timeout=30.0
        )
    return response.json()

# ScanReceipt
@app.post("/api/scanreceipt/extract")
async def scanreceipt_extract(file: UploadFile = File(...)):
    contents = await file.read()
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://127.0.0.1:8002/extract",
            files={"file": (file.filename, contents, file.content_type)},
            timeout=30.0
        )
    return response.json()

@app.get("/scan-receipt")
async def scanreceipt_page(request: Request):
    return templates.TemplateResponse(request=request, name="scanreceipt.html")