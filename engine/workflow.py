from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from agents import pipeline as p


class State(TypedDict, total=False):
    question: str
    sources: list
    findings: str
    audit: str
    conflicts: str
    report: str


STAGES = [("research", "Research", p.research), ("analysis", "Analysis", p.analysis),
          ("fact_check", "Fact check", p.fact_check),
          ("contradiction", "Contradictions", p.contradictions), ("brief", "Report", p.report)]


def build_graph():
    graph, previous = StateGraph(State), START
    for key, _, fn in STAGES:
        graph.add_node(key, fn)
        graph.add_edge(previous, key)
        previous = key
    graph.add_edge(previous, END)
    return graph.compile()
