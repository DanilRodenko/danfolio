import json
from langchain_groq import ChatGroq
from services.legal_agent.graph.state import AgentState
from services.legal_agent.config import GROQ_API_KEY, MODEL_NAME
from services.legal_agent.prompts.extractor import EXTRACTOR_PROMPT

llm = ChatGroq(api_key=GROQ_API_KEY, model=MODEL_NAME)

def extractor_node(state: AgentState) -> dict:
    text = state.get("extracted_text") or state.get("input_text", "")
    user_request = state.get("input_text", "")

    combined = f"CONTRACT TEXT:\n{text}\n\nUSER REQUEST:\n{user_request}"

    response = llm.invoke([
        {"role": "system", "content": EXTRACTOR_PROMPT},
        {"role": "user", "content": combined}
    ])

    try:
        result = json.loads(response.content)
    except json.JSONDecodeError:
        result = {"raw": response.content, "error": "Failed to parse JSON"}

    return {"analysis_result": result}