from pydantic import BaseModel
from typing import Optional


class AnalyzeRequest(BaseModel):
    input_text: Optional[str] = None
    file_path: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "input_text": "This agreement is entered into between...",
                "file_path": None
            }
        }