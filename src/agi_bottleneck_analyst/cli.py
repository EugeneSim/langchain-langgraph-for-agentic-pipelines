import typer

from agi_bottleneck_analyst.config import get_settings
from agi_bottleneck_analyst.graph import compile_graph
from agi_bottleneck_analyst.scope_guard import classify_scope
from agi_bottleneck_analyst.scenario import run_scenarios
from agi_bottleneck_analyst.types import AnalystState

app = typer.Typer(no_args_is_help=False)

MENU_CHOICES = {
    "1": "analyze",
    "2": "sample",
    "3": "scope",
    "4": "scenario",
    "5": "eval",
    "6": "exit",
}

SAMPLE_PROMPTS = [
    "Assess AGI buildout bottlenecks across raw materials, electricity grid constraints, and data center permitting.",
    "Compare transformer lead-time delays versus permitting/cooling bottlenecks for US AI data center expansion over 24 months.",
    "Identify the top three cross-stage constraints that could delay AGI infrastructure deployment and recommend mitigations.",
]


def _print_menu() -> None:
    typer.echo("\n=== AGI Bottleneck Analyst Wizard ===")
    typer.echo("1) Analyze a custom question")
    typer.echo("2) Analyze a predefined sample prompt")
    typer.echo("3) Validate question scope")
    typer.echo("4) Run predefined scenarios")
    typer.echo("5) Evaluation guidance")
    typer.echo("6) Exit")


def _resolve_choice(raw_choice: str) -> str:
    choice = raw_choice.strip()
    if choice not in MENU_CHOICES:
        raise ValueError("Invalid menu option")
    return MENU_CHOICES[choice]


def _live_status_note() -> None:
    settings = get_settings()
    if settings.groq_api_key:
        typer.secho(
            "Live mode: Groq API detected. Specialist findings use real model calls.",
            fg=typer.colors.GREEN,
        )
    else:
        typer.secho(
            "Live mode unavailable: GROQ_API_KEY not set. Falling back to deterministic local outputs.",
            fg=typer.colors.YELLOW,
        )


def _interactive_loop() -> None:
    _live_status_note()
    while True:
        _print_menu()
        raw_choice = typer.prompt("Select option [1-6]", default="1")
        try:
            action = _resolve_choice(raw_choice)
        except ValueError:
            typer.secho("Invalid choice. Please enter a number from 1 to 6.", fg=typer.colors.YELLOW)
            continue

        if action == "analyze":
            question = typer.prompt("Type your analysis question")
            analyze_question(question)
            continue
        if action == "sample":
            typer.echo("\nSample prompts:")
            for idx, prompt in enumerate(SAMPLE_PROMPTS, start=1):
                typer.echo(f"{idx}) {prompt}")
            selected = typer.prompt(f"Select sample [1-{len(SAMPLE_PROMPTS)}]", default="1")
            try:
                selected_idx = int(selected)
                if selected_idx < 1 or selected_idx > len(SAMPLE_PROMPTS):
                    raise ValueError("out of range")
            except Exception:
                typer.secho("Invalid sample choice. Returning to menu.", fg=typer.colors.YELLOW)
                continue
            analyze_question(SAMPLE_PROMPTS[selected_idx - 1])
            continue
        if action == "scope":
            question = typer.prompt("Type a question to scope-check")
            validate_scope(question)
            continue
        if action == "scenario":
            run_scenario()
            continue
        if action == "eval":
            eval_suite()
            continue

        typer.echo("Goodbye.")
        break


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context) -> None:
    if ctx.invoked_subcommand is None:
        _interactive_loop()


@app.command("analyze-question")
def analyze_question(question: str) -> None:
    graph = compile_graph()
    result = graph.invoke({"state": AnalystState(question=question)})
    typer.echo(result["state"].final_report)


@app.command("validate-scope")
def validate_scope(question: str) -> None:
    scope = classify_scope(question)
    typer.echo(f"in_scope={scope.in_scope}")
    typer.echo(scope.reason)


@app.command("run-scenario")
def run_scenario() -> None:
    for risk in run_scenarios():
        typer.echo(
            f"[{risk.stage}] {risk.risk} | severity={risk.severity} | likelihood={risk.likelihood} | "
            f"months={risk.lead_time_impact_months} | mitigation={risk.mitigation}"
        )


@app.command("eval-suite")
def eval_suite() -> None:
    typer.echo("Run `pytest` for deterministic evaluation suite.")


@app.command("start")
def start() -> None:
    _interactive_loop()


if __name__ == "__main__":
    app()

