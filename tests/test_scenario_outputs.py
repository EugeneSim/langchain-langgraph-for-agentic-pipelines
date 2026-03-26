from agi_bottleneck_analyst.scenario import run_scenarios


def test_scenarios_have_positive_impact():
    risks = run_scenarios()
    assert risks
    assert all(r.lead_time_impact_months > 0 for r in risks)
    assert all(r.stage in {"materials", "energy", "infrastructure", "cross_stage"} for r in risks)
    assert all(r.mitigation for r in risks)

