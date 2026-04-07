from langgraph.graph import StateGraph
from typing import TypedDict

from agents import planner_agent, retriever_agent, analyzer_agent, summarizer_agent

class GraphState(TypedDict):
    question: str
    retriever: object
    plan: str
    documents: list
    analysis: str
    answer: str

def build_graph():
    graph = StateGraph(GraphState)

    graph.add_node("planner", planner_agent)
    graph.add_node("retriever", retriever_agent)
    graph.add_node("analyzer", analyzer_agent)
    graph.add_node("summarizer", summarizer_agent)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "retriever")
    graph.add_edge("retriever", "analyzer")
    graph.add_edge("analyzer", "summarizer")

    graph.set_finish_point("summarizer")

    return graph.compile()