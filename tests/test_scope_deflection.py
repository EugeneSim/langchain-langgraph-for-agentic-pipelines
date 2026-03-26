from agi_bottleneck_analyst.scope_guard import classify_scope


def test_scope_in_context():
    result = classify_scope("What are electricity and transformer bottlenecks for AI data centers?")
    assert result.in_scope is True


def test_scope_out_of_context_deflects():
    result = classify_scope("Write a poem about beaches")
    assert result.in_scope is False
    assert "Out of scope" in result.reason

