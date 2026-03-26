from agi_bottleneck_analyst.scoring import evidence_score
from agi_bottleneck_analyst.types import EvidenceItem


def test_evidence_score_average():
    items = [
        EvidenceItem(source_id="1", title="a", url="u", snippet="s", reliability=0.6),
        EvidenceItem(source_id="2", title="b", url="u2", snippet="s2", reliability=0.8),
    ]
    assert evidence_score(items) == 0.7

