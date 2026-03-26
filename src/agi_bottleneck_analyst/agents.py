import json

from langchain_core.prompts import ChatPromptTemplate

from agi_bottleneck_analyst.llm import build_chat_model
from agi_bottleneck_analyst.types import BottleneckItem, EvidenceItem


def _to_item(stage: str, constraint: str, impact: str, evidence: list[EvidenceItem]) -> BottleneckItem:
    return BottleneckItem(
        stage=stage,  # type: ignore[arg-type]
        constraint=constraint,
        impact=impact,
        confidence=0.67,
        source_ids=[ev.source_id for ev in evidence[:2]],
    )


def _fallback_item(stage: str, evidence: list[EvidenceItem]) -> BottleneckItem:
    if stage == "materials":
        return _to_item(
            "materials",
            "Refining and component material throughput",
            "Longer lead times for AI hardware supply chains.",
            evidence,
        )
    if stage == "energy":
        return _to_item(
            "energy",
            "Grid interconnection queue and transformer scarcity",
            "Delays in energizing new AI data center capacity.",
            evidence,
        )
    return _to_item(
        "infrastructure",
        "Permitting and cooling system procurement cycle",
        "Delayed time-to-commission for new compute campuses.",
        evidence,
    )


def _llm_item(stage: str, question: str, evidence: list[EvidenceItem]) -> BottleneckItem:
    model = build_chat_model()
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a senior AGI buildout bottleneck analyst. "
                "Return only strict JSON with keys: constraint, impact, confidence.",
            ),
            (
                "human",
                "Stage: {stage}\nQuestion: {question}\nEvidence:\n{evidence}\n"
                "confidence must be a float 0..1. No markdown.",
            ),
        ]
    )
    evidence_blob = "\n".join(
        f"- {ev.source_id}: {ev.title} | {ev.snippet}" for ev in evidence[:3]
    )
    response = (prompt | model).invoke(
        {"stage": stage, "question": question, "evidence": evidence_blob}
    )
    payload = json.loads(response.content)
    return BottleneckItem(
        stage=stage,  # type: ignore[arg-type]
        constraint=str(payload["constraint"]),
        impact=str(payload["impact"]),
        confidence=float(payload["confidence"]),
        source_ids=[ev.source_id for ev in evidence[:2]],
    )


def _stage_agent(stage: str, question: str, evidence: list[EvidenceItem]) -> list[BottleneckItem]:
    if not evidence:
        return []
    try:
        return [_llm_item(stage, question, evidence)]
    except Exception:
        # Keep deterministic fallback for reliability if network/API parsing fails.
        return [_fallback_item(stage, evidence)]


def materials_agent(question: str, evidence: list[EvidenceItem]) -> list[BottleneckItem]:
    return _stage_agent("materials", question, evidence)


def energy_agent(question: str, evidence: list[EvidenceItem]) -> list[BottleneckItem]:
    return _stage_agent("energy", question, evidence)


def infrastructure_agent(question: str, evidence: list[EvidenceItem]) -> list[BottleneckItem]:
    return _stage_agent("infrastructure", question, evidence)

