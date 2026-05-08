from langchain_groq import ChatGroq
from services.legal_agent.graph.state import AgentState
from services.legal_agent.config import GROQ_API_KEY, MODEL_NAME
from services.legal_agent.prompts.router import ROUTER_PROMPT


llm = ChatGroq(api_key=GROQ_API_KEY, model=MODEL_NAME)

def router_node(state: AgentState) -> dict:
    user_input = state['input_text']

    response = llm.invoke([
        {"role": "system", "content": ROUTER_PROMPT},
        {"role": "user", "content": user_input}
    ])

    tool_choice = response.content.strip().lower()

    if tool_choice not in ['analyzer', 'qa', 'extractor']:
        tool_choice = 'analyzer'

    return {'tool_choice': tool_choice}