# AGI Bottleneck Analyst (LangChain + LangGraph)

Domain-locked research analyst pipeline for AGI/AI buildout bottlenecks, focused on:
- raw materials supply chain constraints,
- electricity generation/transmission constraints,
- infrastructure constraints (data centers, cooling, permitting),
- end-to-end dependency flow.

Out-of-scope questions are intentionally deflected.

For full fork-to-run replication steps, see [INSTRUCTIONS.md](INSTRUCTIONS.md).

## Why this project

This project demonstrates practical and advanced LangGraph orchestration patterns:
- strict scope gate and policy-based deflection,
- multi-agent specialist routing,
- evidence scoring and critic checks,
- stage-gate failure handling,
- scenario risk simulation,
- deterministic testing for reliability.

## Setup (simplest path)

```bash
./scripts/bootstrap_venv.sh
.venv/bin/python -m agi_bottleneck_analyst.cli
```

That is enough for first-time users. The CLI launches an interactive wizard.

For live analyst-quality outputs, ensure `.env` contains a valid `GROQ_API_KEY`.

## Security best practices

- Never commit `.env` or any credential-bearing files.
- Use `.env.example` placeholders only for documentation.
- Do not print or log `GROQ_API_KEY`.
- Review [.cursor/rules/SECURITY.md](.cursor/rules/SECURITY.md) before publishing updates.

## CLI usage

Beginner mode (recommended):

```bash
.venv/bin/python -m agi_bottleneck_analyst.cli
```

Wizard options:
- 1) Analyze custom question
- 2) Analyze predefined sample prompt
- 3) Validate scope
- 4) Run scenarios
- 5) Eval guidance
- 6) Exit

Advanced mode (optional):

```bash
.venv/bin/python -m agi_bottleneck_analyst.cli analyze-question "Assess AGI buildout bottlenecks in US power and data center infrastructure."
.venv/bin/python -m agi_bottleneck_analyst.cli validate-scope "Compare AI data center transformer lead times."
.venv/bin/python -m agi_bottleneck_analyst.cli run-scenario
.venv/bin/python -m agi_bottleneck_analyst.cli eval-suite
.venv/bin/python -m agi_bottleneck_analyst.cli start
```

Live-mode tuning (optional):
- `GROQ_MAX_TOKENS` (default `350`, recommended for free-tier cost control)
- `GROQ_TEMPERATURE` (default `0.1`)
- `LLM_TIMEOUT_SECONDS` (default `20`)

## Pipeline flow

1. Scope guard checks domain fit.
2. Retrieval collects baseline evidence objects.
3. Materials, energy, infrastructure specialists produce structured findings.
4. Critic reviews contradictions and unsupported claims.
5. Scenario engine models shock risks.
6. Synthesis report composes analyst-ready output.

If evidence quality is below threshold, the graph routes to an insufficient-evidence response.

## Verification

Run deterministic tests:

```bash
.venv/bin/python -m pytest
```

Tests include:
- in-scope pipeline orchestration,
- out-of-scope deflection,
- scoring behavior,
- scenario output contracts,
- report structure contract,
- prompt loader required-section validation.

