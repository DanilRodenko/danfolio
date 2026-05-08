from fastapi import APIRouter, HTTPException
from services.legal_agent.schemas.request import AnalyzeRequest
from services.legal_agent.schemas.response import AnalyzeResponse
from services.legal_agent.graph.builder import agent
from services.legal_agent.tools.document_loader import load_document

router = APIRouter(prefix="/legal", tags=["Legal AI Agent"])


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest):
    if not request.input_text and not request.file_path:
        raise HTTPException(
            status_code=400,
            detail="Provide either input_text or file_path"
        )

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
        try:
            state["extracted_text"] = load_document(request.file_path)
        except Exception as e:
            raise HTTPException(status_code=422, detail=f"Failed to load file: {str(e)}")

    try:
        result = agent.invoke(state)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent error: {str(e)}")

    return AnalyzeResponse(
        tool_used=result.get("tool_choice", "unknown"),
        result=result.get("analysis_result", {}),
        error=result.get("error")
    )