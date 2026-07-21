from langgraph.graph import START, END, StateGraph

from backend.graph.nodes import (
    decision_node,
    planner_node,
    constraint_node,
    research_node,
    search_node,
    extract_node,
    marketplace_node,
    ranking_node,
    
)
from backend.graph.state import GraphState


def build_graph():

    builder = StateGraph(GraphState)

    # Nodes
    builder.add_node("planner", planner_node)

    builder.add_node("constraint_extractor", constraint_node)

    builder.add_node("research", research_node)

    builder.add_node("search", search_node)

    builder.add_node("extract", extract_node)

    builder.add_node("marketplace", marketplace_node)

    builder.add_node("ranking", ranking_node)

    builder.add_node("decision", decision_node)
    # Flow
    builder.add_edge(START, "planner")
    builder.add_edge("planner", "constraint_extractor")
    builder.add_edge("constraint_extractor", "research")
    builder.add_edge("research", "search")
    builder.add_edge("search", "extract")
    builder.add_edge("extract", "marketplace")
    builder.add_edge("marketplace", "ranking")
    builder.add_edge("ranking", "decision")
    builder.add_edge("decision", END)
    

    return builder.compile()

graph = build_graph()