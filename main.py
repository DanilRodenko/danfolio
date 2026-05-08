import services.legal_agent.config  # noqa: F401
from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
import httpx
from services.legal_agent.graph.builder import agent
from services.legal_agent.tools.document_loader import load_document
from services.legal_agent.schemas.request import AnalyzeRequest
from services.legal_agent.schemas.response import AnalyzeResponse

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


# Legal Agent
@app.get("/legal-agent")
async def legal_agent_page(request: Request):
    return templates.TemplateResponse(request=request, name="legal_agent.html")

@app.post("/legal/analyze", response_model=AnalyzeResponse)
async def legal_analyze(request: AnalyzeRequest):
    state = {
        "input_text": request.input_text or "",
        "file_path": request.file_path,
        "tool_choice": None,
        "extracted_text": None,
        "analysis_result": None,
        "messages": [],
        "error": None
    }

    if request.file_path:
        state["extracted_text"] = load_document(request.file_path)

    result = agent.invoke(state)

    return AnalyzeResponse(
        tool_used=result.get("tool_choice", "unknown"),
        result=result.get("analysis_result", {}),
        error=result.get("error")
    )