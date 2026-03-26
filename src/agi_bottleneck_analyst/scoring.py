from agi_bottleneck_analyst.types import BottleneckItem, CriticOutput, EvidenceItem


def evidence_score(items: list[EvidenceItem]) -> float:
    if not items:
        return 0.0
    return sum(i.reliability for i in items) / len(items)


def detect_contradictions(findings: list[BottleneckItem]) -> list[str]:
    contradictions: list[str] = []
    seen: dict[str, str] = {}
    for finding in findings:
        key = finding.constraint.lower().strip()
        if key in seen and seen[key] != finding.impact:
            contradictions.append(f"Contradiction for '{finding.constraint}' across stages.")
        seen[key] = finding.impact
    return contradictions


def critic_review(findings: list[BottleneckItem], score: float) -> CriticOutput:
    contradictions = detect_contradictions(findings)
    unsupported = [f.constraint for f in findings if not f.source_ids]
    penalty = min(0.4, 0.1 * (len(contradictions) + len(unsupported)))
    quality = max(0.0, min(1.0, score - penalty))
    return CriticOutput(
        contradictions=contradictions,
        unsupported_claims=unsupported,
        quality_score=quality,
    )

