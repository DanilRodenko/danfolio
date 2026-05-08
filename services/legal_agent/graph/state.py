from typing import Annotated, Optional
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    input_text: str
    file_path: Optional[str]
    tool_choice: Optional[str]
    extracted_text: Optional[str]
    analysis_result: Optional[dict]
    messages: Annotated[list, add_messages]
    error: Optional[str]