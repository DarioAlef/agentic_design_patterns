"""Display para Reasoning Pattern (ReAct)."""

from src.display.formatter import Formatter
from src.utils.constants import PANEL_STYLE_PRIMARY, TRUNCATE_LENGTH


class ReasoningDisplay:
    """Handles display for Reasoning Agent (ReAct pattern)."""

    def __init__(self, formatter: Formatter = None):
        self.formatter = formatter or Formatter()

    def display_step(self, step_num: int, title: str, content: str):
        """Display a single reasoning step."""
        self.formatter.display_panel(
            f"Step {step_num}: {title}",
            content,
            style=PANEL_STYLE_PRIMARY,
            truncate=True
        )

    def display_summary(self, result: dict):
        """Display analysis summary with metrics."""
        metrics = {
            "Total Steps": result["total_iterations"],
            "Execution Time": f"{result['execution_time_seconds']:.2f}s",
            "Pattern": result["pattern"]
        }
        self.formatter.display_table("ReAct Analysis Summary", metrics)

    def display_all_steps(self, reasoning_steps: list):
        """Display all reasoning steps sequentially."""
        self.formatter.print("\n[bold cyan]=== Reasoning Steps ===[/bold cyan]\n")
        for step in reasoning_steps:
            self.display_step(
                step["step"],
                step["name"],
                step["thinking"]
            )
