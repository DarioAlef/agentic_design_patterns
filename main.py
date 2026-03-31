"""
Main CLI entry point for Agentic Design Patterns educational demos.
"""

import typer
from pathlib import Path
from rich.console import Console
from rich.panel import Panel

from src.patterns.reasoning_agent import ReasoningAgent
from src.patterns.learning_agent import LearningAgent
from src.patterns.evaluation_agent import EvaluationAgent

console = Console()
app = typer.Typer(
    name="Agentic Design Patterns",
    help="Educational demos of agentic design patterns: Reasoning, Learning, Evaluation"
)


def load_code_file(file_path: str) -> str:
    """Load code from a file."""
    try:
        path = Path(file_path)
        if not path.exists():
            console.print(f"[red]Error: File not found: {file_path}[/red]")
            raise typer.Exit(1)
        return path.read_text()
    except Exception as e:
        console.print(f"[red]Error reading file: {e}[/red]")
        raise typer.Exit(1)


@app.command()
def reasoning(
    file: str = typer.Option(..., "--file", "-f", help="Python file to analyze"),
):
    """
    Demo 1: Reasoning Techniques (ReAct Pattern)

    Analyzes code step-by-step using the ReAct pattern (Think -> Act -> Observe -> Think).
    Shows iterative reasoning through multiple analysis phases.
    """
    console.print(Panel(
        "[bold cyan]ReAct Pattern (Reasoning Techniques)[/bold cyan]\n"
        "Think → Act → Observe → Think Again",
        border_style="cyan"
    ))

    code = load_code_file(file)

    agent = ReasoningAgent()
    result = agent.run(code)

    console.print("\n[bold green]✓ Analysis Complete[/bold green]")
    console.print(f"[cyan]Total iterations: {result['total_iterations']}[/cyan]")
    console.print(f"[cyan]Execution time: {result['execution_time_seconds']:.2f}s[/cyan]")


@app.command()
def learning(
    file: str = typer.Option(None, "--file", "-f", help="Python file to analyze"),
    interactive: bool = typer.Option(
        True, "--interactive/--no-interactive", help="Enable interactive feedback mode"
    ),
    rounds: int = typer.Option(1, "--rounds", "-r", help="Number of analysis rounds"),
):
    """
    Demo 2: Learning and Adaptation

    Analyzes code and learns from feedback.
    The agent adapts its strategy based on your ratings.
    """
    console.print(Panel(
        "[bold cyan]Learning and Adaptation Pattern[/bold cyan]\n"
        "Feedback → Learning → Behavior Adjustment",
        border_style="cyan"
    ))

    agent = LearningAgent()

    for round_num in range(rounds):
        if file:
            code = load_code_file(file)
        else:
            console.print("\n[yellow]Enter Python code (end with 'END' on a new line):[/yellow]")
            lines = []
            while True:
                line = input()
                if line == "END":
                    break
                lines.append(line)
            code = "\n".join(lines)

        console.print(f"\n[bold cyan]Round {round_num + 1}/{rounds}[/bold cyan]")
        result = agent.run(code, interactive=interactive)

        if not interactive:
            console.print("[yellow]Skipping feedback (non-interactive mode)[/yellow]")

    stats = agent.get_learning_stats()
    console.print("\n[bold green]Learning Session Complete[/bold green]")
    console.print(f"[cyan]Strategies learned: {stats['strategies_learned']}[/cyan]")
    console.print(f"[cyan]Feedback received: {stats['total_feedback_received']}[/cyan]")
    console.print(f"[cyan]Current exploration rate: {stats['current_exploration_rate']:.1%}[/cyan]")


@app.command()
def evaluation(
    file: str = typer.Option(None, "--file", "-f", help="Python file to analyze"),
    num_tasks: int = typer.Option(
        3, "--num-tasks", "-n", help="Number of files to analyze (if directory given)"
    ),
):
    """
    Demo 3: Evaluation and Monitoring

    Analyzes code and evaluates quality using LLM-as-a-Judge.
    Displays comprehensive metrics including quality scores.
    """
    console.print(Panel(
        "[bold cyan]Evaluation and Monitoring Pattern[/bold cyan]\n"
        "Analysis → LLM-as-a-Judge → Metrics & Quality Assessment",
        border_style="cyan"
    ))

    agent = EvaluationAgent()

    # If file is a directory, analyze multiple files
    if file:
        path = Path(file)
        if path.is_dir():
            py_files = list(path.glob("*.py"))[:num_tasks]
            files_to_analyze = py_files
        else:
            files_to_analyze = [path]
    else:
        # Default to example files
        example_dir = Path(__file__).parent / "examples"
        files_to_analyze = list(example_dir.glob("*.py"))[:num_tasks]

    console.print(f"\n[cyan]Analyzing {len(files_to_analyze)} file(s)...[/cyan]\n")

    for file_path in files_to_analyze:
        console.print(f"[bold]File: {file_path.name}[/bold]")
        code = file_path.read_text()
        agent.run(code)
        console.print()

    # Display aggregated metrics
    console.print("\n[bold cyan]=== Aggregated Metrics ===[/bold cyan]")
    agent.display_aggregated_metrics()


@app.command()
def demo_all(
    quick: bool = typer.Option(
        False, "--quick", help="Run quick versions with minimal iterations"
    ),
):
    """
    Run all three demos sequentially with example files.
    """
    console.print(Panel(
        "[bold cyan]Agentic Design Patterns - Complete Demo[/bold cyan]\n"
        "Reasoning → Learning → Evaluation",
        border_style="cyan"
    ))

    example_file = Path(__file__).parent / "examples" / "buggy_code.py"

    if not example_file.exists():
        console.print("[red]Error: Example file not found[/red]")
        raise typer.Exit(1)

    code = example_file.read_text()

    # Demo 1: Reasoning
    console.print("\n" + "="*60)
    console.print("[bold cyan]DEMO 1: REASONING TECHNIQUES (ReAct)[/bold cyan]")
    console.print("="*60)

    reasoning_agent = ReasoningAgent()
    reasoning_result = reasoning_agent.run(code)

    # Demo 2: Learning
    console.print("\n" + "="*60)
    console.print("[bold cyan]DEMO 2: LEARNING AND ADAPTATION[/bold cyan]")
    console.print("="*60)

    learning_agent = LearningAgent()
    learning_result = learning_agent.run(code, interactive=False)

    # Demo 3: Evaluation
    console.print("\n" + "="*60)
    console.print("[bold cyan]DEMO 3: EVALUATION AND MONITORING[/bold cyan]")
    console.print("="*60)

    evaluation_agent = EvaluationAgent()
    evaluation_result = evaluation_agent.run(code)

    console.print("\n" + "="*60)
    console.print("[bold green]ALL DEMOS COMPLETED[/bold green]")
    console.print("="*60)


@app.command()
def compare():
    """
    Compare the three patterns side-by-side on the same code.
    """
    console.print(Panel(
        "[bold cyan]Pattern Comparison[/bold cyan]\n"
        "Side-by-side analysis using all three patterns",
        border_style="cyan"
    ))

    example_file = Path(__file__).parent / "examples" / "security_issues.py"

    if not example_file.exists():
        console.print("[red]Error: Example file not found[/red]")
        raise typer.Exit(1)

    code = example_file.read_text()

    console.print("\n[bold cyan]Code to analyze:[/bold cyan]")
    console.print(code[:300] + "...\n")

    # Run all three patterns
    from rich.table import Table
    from datetime import datetime

    table = Table(title="Pattern Comparison", show_header=True, header_style="bold cyan")
    table.add_column("Pattern", style="cyan")
    table.add_column("Time (s)", style="green")
    table.add_column("Key Feature", style="magenta")

    console.print("[bold yellow]Running all patterns...[/bold yellow]\n")

    # Reasoning
    reasoning_agent = ReasoningAgent()
    reasoning_start = datetime.now()
    reasoning_agent.run(code)
    reasoning_time = (datetime.now() - reasoning_start).total_seconds()
    table.add_row(
        "ReAct (Reasoning)",
        f"{reasoning_time:.2f}",
        "Iterative step-by-step thinking"
    )

    # Learning
    learning_agent = LearningAgent()
    learning_start = datetime.now()
    learning_agent.run(code, interactive=False)
    learning_time = (datetime.now() - learning_start).total_seconds()
    table.add_row(
        "Learning & Adaptation",
        f"{learning_time:.2f}",
        "Feedback-driven improvement"
    )

    # Evaluation
    evaluation_agent = EvaluationAgent()
    evaluation_start = datetime.now()
    evaluation_agent.run(code)
    evaluation_time = (datetime.now() - evaluation_start).total_seconds()
    table.add_row(
        "Evaluation & Monitoring",
        f"{evaluation_time:.2f}",
        "LLM-as-a-Judge quality assessment"
    )

    console.print(table)


@app.callback()
def main_callback(ctx: typer.Context):
    """Agentic Design Patterns - Educational Demos"""
    # Check if .env file exists and has GROQ_API_KEY
    if ctx.invoked_subcommand is not None:
        from dotenv import load_dotenv
        import os

        load_dotenv()

        if not os.getenv("GROQ_API_KEY"):
            console.print(
                Panel(
                    "[yellow]⚠️  GROQ_API_KEY not found![/yellow]\n\n"
                    "Please create a [bold].env[/bold] file in the project root with:\n"
                    "[cyan]GROQ_API_KEY=your_key_here[/cyan]",
                    title="Configuration Required",
                    border_style="yellow"
                )
            )
            raise typer.Exit(1)


if __name__ == "__main__":
    app()
