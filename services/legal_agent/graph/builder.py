from langgraph.graph import StateGraph, START, END
from services.legal_agent.graph.state import AgentState
from services.legal_agent.graph.nodes.router import router_node
from services.legal_agent.graph.nodes.analyzer import analyzer_node
from services.legal_agent.graph.nodes.qa import qa_node
from services.legal_agent.graph.nodes.extractor import extractor_node


def route_decision(state: AgentState) -> str:
    return state.get("tool_choice", "analyzer")


def build_graph():
    graph = StateGraph(AgentState)

    # добавляем nodes
    graph.add_node("router", router_node)
    graph.add_node("analyzer", analyzer_node)
    graph.add_node("qa", qa_node)
    graph.add_node("extractor", extractor_node)

    # обычные рёбра
    graph.add_edge(START, "router")
    graph.add_edge("analyzer", END)
    graph.add_edge("qa", END)
    graph.add_edge("extractor", END)

    # условное ребро после router
    graph.add_conditional_edges(
        "router",
        route_decision,
        {
            "analyzer": "analyzer",
            "qa": "qa",
            "extractor": "extractor"
        }
    )

    return graph.compile()


agent = build_graph()