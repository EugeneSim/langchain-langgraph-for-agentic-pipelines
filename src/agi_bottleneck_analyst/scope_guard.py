from agi_bottleneck_analyst.types import ScopeResult


DEFLECTION = (
    "Out of scope: I only handle AGI/AI buildout bottleneck analysis across raw "
    "materials, electricity, infrastructure, and end-to-end flow constraints. "
    "Please reframe your request in that context."
)

IN_SCOPE_KEYWORDS = {
    "materials",
    "lithium",
    "copper",
    "rare earth",
    "supply chain",
    "electricity",
    "grid",
    "power",
    "transmission",
    "substation",
    "infrastructure",
    "data center",
    "datacenter",
    "transformer",
    "cooling",
    "permitting",
    "end-to-end",
    "bottleneck",
    "agi",
    "ai buildout",
}


def classify_scope(question: str) -> ScopeResult:
    lower = question.lower()
    in_scope = any(token in lower for token in IN_SCOPE_KEYWORDS)
    if in_scope:
        return ScopeResult(in_scope=True, reason="Question matches AGI buildout domain taxonomy.")
    return ScopeResult(in_scope=False, reason=DEFLECTION)

