from pathlib import Path

from agi_bottleneck_analyst.prompt_loader import load_prompt_blocks


def test_prompt_loader_reads_required_sections():
    path = Path(__file__).resolve().parents[1] / ".cursor" / "rules" / "system_prompts.md"
    blocks = load_prompt_blocks(path)
    assert "GLOBAL_POLICY" in blocks
    assert "SCOPE_GUARD" in blocks
    assert "SUPERVISOR" in blocks

