from agi_bottleneck_analyst.graph import compile_graph
from agi_bottleneck_analyst.types import AnalystState


def test_graph_runs_full_pipeline_for_in_scope_question():
    graph = compile_graph()
    result = graph.invoke({"state": AnalystState(question="Analyze AGI buildout bottlenecks across materials, electricity, and data center infrastructure.")})
    state = result["state"]
    assert state.materials_findings
    assert state.energy_findings
    assert state.infrastructure_findings
    assert state.critic is not None
    assert "AGI Buildout Bottleneck Analyst Report" in state.final_report

