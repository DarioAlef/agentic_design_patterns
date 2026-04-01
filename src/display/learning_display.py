"""Display para Learning Pattern."""

from src.display.formatter import Formatter
from src.utils.constants import PANEL_STYLE_PRIMARY


class LearningDisplay:
    """Handles display for Learning Agent."""

    def __init__(self, formatter: Formatter = None):
        self.formatter = formatter or Formatter()

    def display_strategy_selected(self, strategy_name: str, description: str):
        """Display selected strategy information."""
        self.formatter.display_panel(
            "Strategy Selected",
            f"{strategy_name}: {description}",
            style=PANEL_STYLE_PRIMARY
        )

    def display_analysis(self, analysis: str):
        """Display agent analysis."""
        self.formatter.display_panel(
            "Analysis",
            analysis[:300] + "..." if len(analysis) > 300 else analysis,
            style=PANEL_STYLE_PRIMARY
        )

    def display_summary(self, result: dict):
        """Display learning session summary."""
        metrics = {
            "Pattern": result["pattern"],
            "Strategy Used": result["strategy_used"]["name"],
            "Exploration Rate": f"{result['exploration_rate']:.1%}",
            "Execution Time": f"{result['execution_time_seconds']:.2f}s",
            "Knowledge Base Size": str(len(result.get("knowledge_base", {})))
        }
        self.formatter.display_table("Learning Agent Summary", metrics)

    def display_feedback_prompt(self):
        """Display feedback request."""
        self.formatter.print("\n[bold yellow]Provide feedback on analysis quality[/bold yellow]")
        self.formatter.print("Rate from 1-10 (1=poor, 10=excellent): ", end="")

    def display_feedback_result(self, score: float, improved: bool):
        """Display feedback processing result."""
        status = "[green]✓ Good feedback - reducing exploration[/green]" if improved \
                 else "[yellow]⚠️  Negative feedback - increasing exploration[/yellow]"
        self.formatter.print(f"\nFeedback received: {score:.1%}")
        self.formatter.print(status)

    def display_learning_stats(self, stats: dict):
        """Display learning statistics."""
        metrics = {
            "Strategies Learned": stats["strategies_learned"],
            "Feedback Received": stats["total_feedback_received"],
            "Current Exploration Rate": f"{stats['current_exploration_rate']:.1%}"
        }
        self.formatter.display_table("Learning Statistics", metrics)
