from agi_bottleneck_analyst.types import EvidenceItem

MATCH_KEYWORDS = ["ai", "agi", "grid", "data center", "materials", "bottleneck"]


def retrieve_evidence(question: str) -> list[EvidenceItem]:
    # Deterministic seed dataset for local runs and tests.
    records = [
        EvidenceItem(
            source_id="src_materials_1",
            title="Copper Supply and Grid Expansion Constraints",
            url="https://example.org/materials-copper-grid",
            snippet="Copper refining bottlenecks can delay transformer and cable production.",
            source_type="industry_report",
            reliability=0.72,
        ),
        EvidenceItem(
            source_id="src_energy_1",
            title="Interconnection Queue Delays in Power Grids",
            url="https://example.org/interconnection-queue",
            snippet="Large loads face multiyear interconnection timelines in constrained regions.",
            source_type="policy_brief",
            reliability=0.76,
        ),
        EvidenceItem(
            source_id="src_infra_1",
            title="Data Center Buildout Lead Times",
            url="https://example.org/datacenter-lead-times",
            snippet="Permitting, transformer lead times, and cooling equipment are frequent blockers.",
            source_type="market_analysis",
            reliability=0.74,
        ),
    ]
    context = question.lower()
    matched: list[EvidenceItem] = []
    for record in records:
        searchable = f"{context} {record.snippet.lower()}"
        if any(keyword in searchable for keyword in MATCH_KEYWORDS):
            matched.append(record)
    return matched

