# Replication Instructions

This guide is intended for any contributor who forks this repository and wants a clean, reproducible setup.

## 1) Prerequisites

- OS: macOS/Linux (Windows users can use WSL).
- Python: 3.11 or newer.
- Git: latest stable.
- Groq API key for live model-backed runs.

## 2) Fork and clone

1. Fork this repository on GitHub.
2. Clone your fork locally:

```bash
git clone <your-fork-url>
cd langchain-langgraph-for-agentic-pipelines
```

## 3) Bootstrap isolated environment (mandatory)

Run the bootstrap script from the repository root:

```bash
./scripts/bootstrap_venv.sh
```

What it does:
- creates `.venv/` if missing,
- upgrades installer tooling,
- installs project + dev dependencies in editable mode,
- creates `.env` from `.env.example` if `.env` does not exist.
- configures a ready-to-run local setup with Groq env placeholders.

## 4) Configure environment variables

Edit `.env` and set your real key:

```bash
GROQ_API_KEY=your_real_key_here
GROQ_MODEL=llama-3.1-70b-versatile
GROQ_MAX_TOKENS=350
GROQ_TEMPERATURE=0.1
LLM_TIMEOUT_SECONDS=20
```

Security notes:
- Do not commit `.env`.
- Only commit `.env.example` placeholders.

## 5) Activate environment

```bash
source .venv/bin/activate
```

You can also run commands without activation by using `.venv/bin/python`.

## 6) Verify installation

Run tests:

```bash
.venv/bin/python -m pytest
```

Expected outcome:
- all tests pass.

## 7) Run the project

First-time user path (recommended, no code knowledge required):

```bash
.venv/bin/python -m agi_bottleneck_analyst.cli
```

Then follow the numbered menu (MCQ style) and type your question when prompted.

If you want to test immediately, choose the sample prompt option from the menu (`2`) and select sample `1`, then exit with `6`.

Analyze an in-scope question:

```bash
.venv/bin/python -m agi_bottleneck_analyst.cli analyze-question "Assess AGI buildout bottlenecks across materials, electricity, and data center infrastructure."
```

Validate whether a prompt is in scope:

```bash
.venv/bin/python -m agi_bottleneck_analyst.cli validate-scope "Compare transformer lead-time constraints for AI data centers."
```

Run built-in scenario outputs:

```bash
.venv/bin/python -m agi_bottleneck_analyst.cli run-scenario
```

Run evaluation shortcut:

```bash
.venv/bin/python -m agi_bottleneck_analyst.cli eval-suite
```

## 8) Project behavior summary

- The system is domain-locked to AGI/AI buildout bottlenecks.
- Out-of-scope prompts are deflected by policy.
- Output includes bottleneck findings, risk register elements, and assumptions.

## 9) Common troubleshooting

- **`python` not found**: use `python3` or `.venv/bin/python`.
- **Import errors during tests**: rerun `./scripts/bootstrap_venv.sh`.
- **Missing API key errors**: ensure `.env` has `GROQ_API_KEY`.
- **Permission denied for script**: run `chmod +x ./scripts/bootstrap_venv.sh`.

## 10) Contributor checklist before pushing

- Use the local `.venv` only.
- Run tests and ensure pass.
- Confirm no secrets are committed.
- Update docs (`README.md`, `INSTRUCTIONS.md`, `.cursor/rules/MISTAKES.md`) when behavior/setup changes.
