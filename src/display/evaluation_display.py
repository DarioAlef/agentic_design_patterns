"""Display para Evaluation Pattern."""

from rich.table import Table
from src.display.formatter import Formatter
from src.utils.constants import PANEL_STYLE_PRIMARY


class EvaluationDisplay:
    """Handles display for Evaluation Agent."""

    def __init__(self, formatter: Formatter = None):
        self.formatter = formatter or Formatter()

    def display_evaluation_scores(self, judge_scores: dict):
        """Display judge evaluation scores with progress bars."""
        self.formatter.print("\n[bold cyan]=== Judge Evaluation ===[/bold cyan]\n")

        for criterion in ["completeness", "accuracy", "clarity", "actionability"]:
            score = judge_scores.get(criterion, 0.5)
            bar = self.formatter.progress_bar(
                f"{criterion.capitalize()}",
                score,
                1.0,
                width=10
            )
            self.formatter.print(bar)

        overall = judge_scores.get("overall_score", 0.5)
        overall_bar = self.formatter.progress_bar("Overall", overall, 1.0, width=10)
        self.formatter.print(f"\n[bold]{overall_bar}[/bold]")

    def display_execution_metrics(self, result: dict):
        """Display execution metrics."""
        metrics_dict = {
            "Execution Time": f"{result['execution_time_seconds']:.2f}s",
            "Tokens (est.)": str(result['tokens_estimated']),
            "Judge Score": f"{result['judge_evaluation']['overall_score']:.2f}"
        }
        self.formatter.display_table("Execution Metrics", metrics_dict)

    def display_summary(self, result: dict):
        """Display evaluation summary."""
        metrics_dict = {
            "Pattern": result["pattern"],
            "Execution Time": f"{result['execution_time_seconds']:.2f}s",
            "Tokens (est.)": str(result['tokens_estimated']),
            "Judge Score": f"{result['judge_evaluation']['overall_score']:.2f}"
        }
        self.formatter.display_table("Evaluation Summary", metrics_dict)

    def display_aggregated_metrics(self, metrics_summary: dict, evaluations: list):
        """Display aggregated metrics across all evaluations."""
        metrics_dict = {
            "Total Responses": metrics_summary["total_responses"],
            "Avg Judge Score": f"{metrics_summary['avg_judge_score']:.2f}",
            "Total Tokens": metrics_summary["total_tokens"],
            "Avg Latency": f"{metrics_summary['avg_latency_ms']:.0f}ms"
        }
        self.formatter.display_table("Aggregated Metrics", metrics_dict)

        if evaluations:
            self.formatter.print("\n[bold cyan]=== Evaluation History ===[/bold cyan]\n")
            table = Table(show_header=True, header_style="bold cyan")
            table.add_column("ID", style="cyan")
            table.add_column("Overall Score", style="green")
            table.add_column("Completeness", style="magenta")
            table.add_column("Accuracy", style="magenta")

            for idx, eval_result in enumerate(evaluations, 1):
                scores = eval_result["judge_evaluation"]
                table.add_row(
                    str(idx),
                    f"{scores['overall_score']:.2f}",
                    f"{scores['completeness']:.2f}",
                    f"{scores['accuracy']:.2f}"
                )

            self.formatter.console.print(table)
