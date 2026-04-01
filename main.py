"""
Main CLI entry point - Dispatcher for Agentic Design Patterns demos.
Simplified to use new modular agent structure.
"""

import typer
from pathlib import Path
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# Import new modular agents
from src.agents.patterns import ReasoningAgent, LearningAgent, EvaluationAgent
from src.cli.base_command import BaseCommand

console = Console()
app = typer.Typer(
    name="Agentic Design Patterns",
    help="Educational demos of agentic design patterns"
)
cmd = BaseCommand()


@app.command()
def reasoning(file: str = typer.Option(..., "--file", "-f", help="Python file to analyze")):
    """Demo 1: Reasoning Techniques (ReAct Pattern)"""
    cmd.print_header(
        "ReAct Pattern (Reasoning Techniques)",
        "Think → Act → Observe → Think Again"
    )
    code = cmd.load_code_file(file)
    agent = ReasoningAgent()
    result = agent.run(code)
    cmd.print_success("Analysis Complete")
    cmd.print_info(f"Total iterations: {result['total_iterations']} | Time: {result['execution_time_seconds']:.2f}s")


@app.command()
def learning(
    file: str = typer.Option(None, "--file", "-f", help="Python file to analyze"),
    interactive: bool = typer.Option(True, "--interactive/--no-interactive", help="Enable feedback mode"),
    rounds: int = typer.Option(1, "--rounds", "-r", help="Number of rounds"),
):
    """Demo 2: Learning and Adaptation"""
    cmd.print_header(
        "Learning and Adaptation Pattern",
        "Feedback → Learning → Behavior Adjustment"
    )
    agent = LearningAgent()

    for round_num in range(rounds):
        if file:
            code = cmd.load_code_file(file)
        else:
            console.print("\n[yellow]Enter Python code (end with 'END'):[/yellow]")
            lines = []
            while True:
                line = input()
                if line == "END":
                    break
                lines.append(line)
            code = "\n".join(lines)

        console.print(f"\n[bold cyan]Round {round_num + 1}/{rounds}[/bold cyan]")
        agent.run(code, interactive=interactive)

    stats = agent.get_learning_stats()
    cmd.print_success("Learning Session Complete")
    cmd.print_info(f"Strategies learned: {stats['strategies_learned']} | Feedback: {stats['total_feedback_received']} | Exploration: {stats['current_exploration_rate']:.1%}")


@app.command()
def evaluation(
    file: str = typer.Option(None, "--file", "-f", help="Python file to analyze"),
    num_tasks: int = typer.Option(3, "--num-tasks", "-n", help="Number of files"),
):
    """Demo 3: Evaluation and Monitoring"""
    cmd.print_header(
        "Evaluation and Monitoring Pattern",
        "Analysis → LLM-as-a-Judge → Metrics"
    )
    agent = EvaluationAgent()

    # Determine files to analyze
    if file:
        path = Path(file)
        files = list(path.glob("*.py"))[:num_tasks] if path.is_dir() else [path]
    else:
        example_dir = Path(__file__).parent / "src" / "examples"
        files = list(example_dir.glob("*.py"))[:num_tasks]

    console.print(f"\n[cyan]Analyzing {len(files)} file(s)...[/cyan]\n")
    for file_path in files:
        console.print(f"[bold]File: {file_path.name}[/bold]")
        agent.run(file_path.read_text())
        console.print()

    console.print("\n[bold cyan]=== Aggregated Metrics ===[/bold cyan]")
    agent.display_aggregated_metrics()


@app.command()
def demo_all():
    """Run all three demos sequentially"""
    cmd.print_header(
        "Agentic Design Patterns - Complete Demo",
        "Reasoning → Learning → Evaluation"
    )

    example_file = Path(__file__).parent / "src" / "examples" / "buggy_code.py"
    if not example_file.exists():
        console.print("[red]Error: Example file not found[/red]")
        raise typer.Exit(1)

    code = example_file.read_text()

    # Demo 1
    console.print("\n" + "="*60)
    console.print("[bold cyan]DEMO 1: REASONING (ReAct)[/bold cyan]")
    console.print("="*60)
    ReasoningAgent().run(code)

    # Demo 2
    console.print("\n" + "="*60)
    console.print("[bold cyan]DEMO 2: LEARNING[/bold cyan]")
    console.print("="*60)
    LearningAgent().run(code, interactive=False)

    # Demo 3
    console.print("\n" + "="*60)
    console.print("[bold cyan]DEMO 3: EVALUATION[/bold cyan]")
    console.print("="*60)
    EvaluationAgent().run(code)

    console.print("\n" + "="*60)
    console.print("[bold green]ALL DEMOS COMPLETED[/bold green]")
    console.print("="*60)


@app.command()
def compare():
    """Compare patterns side-by-side"""
    cmd.print_header(
        "Pattern Comparison",
        "Side-by-side analysis"
    )

    example_file = Path(__file__).parent / "src" / "examples" / "security_issues.py"
    if not example_file.exists():
        console.print("[red]Error: Example file not found[/red]")
        raise typer.Exit(1)

    code = example_file.read_text()
    console.print("\n[bold cyan]Code to analyze:[/bold cyan]")
    console.print(code[:300] + "...\n")

    table = Table(title="Pattern Comparison", show_header=True, header_style="bold cyan")
    table.add_column("Pattern", style="cyan")
    table.add_column("Time (s)", style="green")
    table.add_column("Key Feature", style="magenta")

    console.print("[bold yellow]Running all patterns...[/bold yellow]\n")

    # Reasoning
    start = datetime.now()
    ReasoningAgent().run(code)
    table.add_row("ReAct (Reasoning)", f"{(datetime.now() - start).total_seconds():.2f}", "Iterative step-by-step")

    # Learning
    start = datetime.now()
    LearningAgent().run(code, interactive=False)
    table.add_row("Learning & Adaptation", f"{(datetime.now() - start).total_seconds():.2f}", "Feedback-driven")

    # Evaluation
    start = datetime.now()
    EvaluationAgent().run(code)
    table.add_row("Evaluation & Monitoring", f"{(datetime.now() - start).total_seconds():.2f}", "LLM-as-a-Judge")

    console.print(table)


@app.callback()
def main_callback(ctx: typer.Context):
    """Verify configuration before running commands"""
    if ctx.invoked_subcommand is not None:
        from dotenv import load_dotenv
        import os
        load_dotenv()
        if not os.getenv("GROQ_API_KEY"):
            console.print(Panel(
                "[yellow]⚠️  GROQ_API_KEY not found![/yellow]\n\n"
                "Please create a [bold].env[/bold] file with:\n"
                "[cyan]GROQ_API_KEY=your_key_here[/cyan]",
                title="Configuration Required",
                border_style="yellow"
            ))
            raise typer.Exit(1)


if __name__ == "__main__":
    app()
