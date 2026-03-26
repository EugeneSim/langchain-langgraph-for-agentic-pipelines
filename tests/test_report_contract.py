from agi_bottleneck_analyst.reports import build_report
from agi_bottleneck_analyst.types import AnalystState


def test_report_sections_present():
    report = build_report(AnalystState(question="AGI bottlenecks?"))
    assert "AGI Buildout Bottleneck Analyst Report" in report
    assert "Executive Summary" in report
    assert "Dependency Chain Context" in report
    assert "Actionable Findings by Stage" in report
    assert "Prioritized Recommendations" in report
    assert "Risk Register" in report
    assert "Assumptions and Data Quality" in report

