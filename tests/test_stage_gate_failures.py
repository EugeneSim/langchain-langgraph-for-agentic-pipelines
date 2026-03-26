from agi_bottleneck_analyst.graph import compile_graph
from agi_bottleneck_analyst.types import AnalystState


def test_out_of_scope_terminates_with_deflection():
    graph = compile_graph()
    result = graph.invoke({"state": AnalystState(question="How to bake sourdough bread?")})
    state = result["state"]
    assert "Out of scope" in state.final_report

