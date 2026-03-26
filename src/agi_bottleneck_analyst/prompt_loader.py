from pathlib import Path


def load_prompt_blocks(path: str | Path) -> dict[str, str]:
    text = Path(path).read_text(encoding="utf-8")
    blocks: dict[str, str] = {}
    current_key = None
    current_lines: list[str] = []
    for line in text.splitlines():
        if line.startswith("# "):
            if current_key:
                blocks[current_key] = "\n".join(current_lines).strip()
            current_key = line.replace("# ", "").strip()
            current_lines = []
            continue
        current_lines.append(line)
    if current_key:
        blocks[current_key] = "\n".join(current_lines).strip()
    if "GLOBAL_POLICY" not in blocks or "SCOPE_GUARD" not in blocks:
        raise ValueError("system_prompts.md missing required sections")
    return blocks

