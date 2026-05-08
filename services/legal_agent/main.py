import services.legal_agent.config  # noqa: F401 — активирует LangSmith до всего остального
from fastapi import FastAPI
from services.legal_agent.api.router import router

app = FastAPI(
    title="Legal AI Agent",
    description="Multi-tool legal document analysis powered by LangGraph + Groq",
    version="1.0.0"
)

app.include_router(router)


@app.get("/health")
async def health():
    return {"status": "ok", "service": "legal-ai-agent"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("services.legal_agent.main:app", host="0.0.0.0", port=8001, reload=True)