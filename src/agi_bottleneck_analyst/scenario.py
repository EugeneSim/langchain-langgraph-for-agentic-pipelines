from agi_bottleneck_analyst.types import RiskItem


def run_scenarios() -> list[RiskItem]:
    return [
        RiskItem(
            stage="energy",
            risk="Transformer manufacturing delays",
            severity="high",
            likelihood="high",
            lead_time_impact_months=12,
            mitigation="Secure long-term procurement contracts and alternate suppliers.",
            source_ids=["src_energy_1", "src_infra_1"],
        ),
        RiskItem(
            stage="infrastructure",
            risk="Permitting and environmental review lag",
            severity="high",
            likelihood="medium",
            lead_time_impact_months=9,
            mitigation="Front-load permitting and regional policy engagement.",
            source_ids=["src_infra_1"],
        ),
    ]

