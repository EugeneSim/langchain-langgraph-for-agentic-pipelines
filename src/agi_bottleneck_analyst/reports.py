from agi_bottleneck_analyst.scoring import evidence_score
from agi_bottleneck_analyst.types import AnalystState, BottleneckItem


def _top_constraint(items: list[BottleneckItem]) -> str:
    if not items:
        return "No material constraint identified yet."
    return f"{items[0].constraint}: {items[0].impact}"


def _fmt_stage_action(label: str, items: list[BottleneckItem]) -> str:
    lines = [f"### {label}"]
    if not items:
        lines.append("- No validated findings yet.")
        lines.append("- Next data action: provide additional evidence for this stage.")
        return "\n".join(lines)
    for i in items:
        source_str = ", ".join(i.source_ids) if i.source_ids else "none"
        lines.append(f"- Bottleneck: {i.constraint}")
        lines.append(f"- Operational impact: {i.impact}")
        lines.append(f"- Confidence: {i.confidence:.2f} | Evidence IDs: {source_str}")
        lines.append("- Analyst next action: validate regional lead-times and update confidence after source expansion.")
    return "\n".join(lines)


def build_report(state: AnalystState) -> str:
    avg_evidence = evidence_score(state.evidence)
    quality = state.critic.quality_score if state.critic else 0.0
    contradictions = state.critic.contradictions if state.critic else []
    unsupported = state.critic.unsupported_claims if state.critic else []

    m_top = _top_constraint(state.materials_findings)
    e_top = _top_constraint(state.energy_findings)
    i_top = _top_constraint(state.infrastructure_findings)

    recommendation_lines = [
        "- 0-30 days: lock transformer and interconnection counterparties for priority sites; track queue milestones weekly.",
        "- 30-90 days: build a materials-to-grid critical path model with supplier redundancy assumptions.",
        "- 90+ days: pre-negotiate permitting/cooling packages for target expansion regions.",
    ]

    divider = "-" * 72
    sections = [
        "# AGI Buildout Bottleneck Analyst Report",
        f"Question: {state.question}",
        "",
        divider,
        "## Executive Summary",
        f"- Evidence strength score: {avg_evidence:.2f}",
        f"- Internal quality score: {quality:.2f}",
        f"- Key bottlenecks observed: materials, electricity, and infrastructure all show binding constraints.",
        "- Decision posture: proceed with staged expansion only where power delivery and permitting timelines are contract-backed.",
        "",
        divider,
        "## Dependency Chain Context",
        f"- Materials -> Electricity: {m_top}",
        f"- Electricity -> Infrastructure: {e_top}",
        f"- Infrastructure -> Deployment Throughput: {i_top}",
        "",
        divider,
        "## Actionable Findings by Stage",
        _fmt_stage_action("Materials", state.materials_findings),
        _fmt_stage_action("Energy", state.energy_findings),
        _fmt_stage_action("Infrastructure", state.infrastructure_findings),
        "",
        divider,
        "## Prioritized Recommendations",
        *recommendation_lines,
        "",
        divider,
        "## Risk Register",
    ]
    for risk in state.scenario_risks:
        source_str = ", ".join(risk.source_ids) if risk.source_ids else "none"
        sections.append(
            f"- [{risk.stage}] {risk.risk} | severity={risk.severity} | likelihood={risk.likelihood} | "
            f"lead_time_impact_months={risk.lead_time_impact_months} | mitigation={risk.mitigation} | sources={source_str}"
        )
    sections.extend(
        [
            "",
            divider,
            "## Quality, Contradictions, and Caveats",
            f"- Contradictions detected: {contradictions if contradictions else 'none'}",
            f"- Unsupported claims: {unsupported if unsupported else 'none'}",
            "- Interpretation note: this is a structured decision-support output, not investment or policy advice.",
            "",
            divider,
            "## Assumptions and Data Quality",
            "- Findings are derived from the current evidence subset and should be stress-tested with region-specific data.",
            "- Confidence scores should be revised upward only after adding independent external sources.",
            "- Use this report as a planning baseline and rerun after each major infrastructure or policy change.",
        ]
    )
    return "\n".join(sections)

