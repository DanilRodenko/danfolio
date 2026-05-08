from pydantic import BaseModel
from typing import Optional


class AnalyzeResponse(BaseModel):
    tool_used: str
    result: dict
    error: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "tool_used": "analyzer",
                "result": {
                    "summary": "Service agreement between...",
                    "risks": ["No limitation of liability clause"],
                    "red_flags": ["Automatic renewal clause"],
                    "recommendation": "Review before signing"
                },
                "error": None
            }
        }