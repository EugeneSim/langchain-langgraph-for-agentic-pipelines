from typing import TypedDict

from langgraph.graph import END, StateGraph

from agi_bottleneck_analyst.agents import energy_agent, infrastructure_agent, materials_agent
from agi_bottleneck_analyst.config import get_settings
from agi_bottleneck_analyst.reports import build_report
from agi_bottleneck_analyst.retrieval import retrieve_evidence
from agi_bottleneck_analyst.scenario import run_scenarios
from agi_bottleneck_analyst.scoring import critic_review, evidence_score
from agi_bottleneck_analyst.scope_guard import classify_scope
from agi_bottleneck_analyst.types import AnalystState


class GraphState(TypedDict):
    state: AnalystState


def scope_guard_node(payload: GraphState) -> GraphState:
    state = payload["state"]
    state.scope = classify_scope(state.question)
    if not state.scope.in_scope:
        state.final_report = state.scope.reason
    return {"state": state}


def retrieve_node(payload: GraphState) -> GraphState:
    state = payload["state"]
    state.evidence = retrieve_evidence(state.question)
    return {"state": state}


def materials_node(payload: GraphState) -> GraphState:
    state = payload["state"]
    state.materials_findings = materials_agent(state.question, state.evidence)
    return {"state": state}


def energy_node(payload: GraphState) -> GraphState:
    state = payload["state"]
    state.energy_findings = energy_agent(state.question, state.evidence)
    return {"state": state}


def infrastructure_node(payload: GraphState) -> GraphState:
    state = payload["state"]
    state.infrastructure_findings = infrastructure_agent(state.question, state.evidence)
    return {"state": state}


def critic_node(payload: GraphState) -> GraphState:
    state = payload["state"]
    findings = state.materials_findings + state.energy_findings + state.infrastructure_findings
    state.critic = critic_review(findings, evidence_score(state.evidence))
    return {"state": state}


def scenario_node(payload: GraphState) -> GraphState:
    state = payload["state"]
    state.scenario_risks = run_scenarios()
    return {"state": state}


def report_node(payload: GraphState) -> GraphState:
    state = payload["state"]
    state.final_report = build_report(state)
    return {"state": state}


def insufficient_evidence_node(payload: GraphState) -> GraphState:
    state = payload["state"]
    state.final_report = (
        "Insufficient evidence to produce a reliable AGI buildout bottleneck assessment. "
        "Please provide a narrower region/timeframe or additional source corpus."
    )
    return {"state": state}


def _scope_router(payload: GraphState) -> str:
    return "retrieve" if payload["state"].scope and payload["state"].scope.in_scope else "end"


def _evidence_router(payload: GraphState) -> str:
    state = payload["state"]
    settings = get_settings()
    if evidence_score(state.evidence) < settings.min_evidence_score:
        return "insufficient"
    return "materials"


def _critic_router(payload: GraphState) -> str:
    critic = payload["state"].critic
    if critic is None or critic.quality_score < 0.35:
        return "insufficient"
    return "scenario"


def compile_graph():
    graph = StateGraph(GraphState)
    graph.add_node("scope", scope_guard_node)
    graph.add_node("retrieve", retrieve_node)
    graph.add_node("materials", materials_node)
    graph.add_node("energy", energy_node)
    graph.add_node("infrastructure", infrastructure_node)
    graph.add_node("critic", critic_node)
    graph.add_node("scenario", scenario_node)
    graph.add_node("report", report_node)
    graph.add_node("insufficient", insufficient_evidence_node)

    graph.set_entry_point("scope")
    graph.add_conditional_edges("scope", _scope_router, {"retrieve": "retrieve", "end": END})
    graph.add_conditional_edges("retrieve", _evidence_router, {"materials": "materials", "insufficient": "insufficient"})
    graph.add_edge("materials", "energy")
    graph.add_edge("energy", "infrastructure")
    graph.add_edge("infrastructure", "critic")
    graph.add_conditional_edges("critic", _critic_router, {"scenario": "scenario", "insufficient": "insufficient"})
    graph.add_edge("scenario", "report")
    graph.add_edge("report", END)
    graph.add_edge("insufficient", END)

    return graph.compile()

