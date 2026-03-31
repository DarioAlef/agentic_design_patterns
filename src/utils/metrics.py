"""Metrics collection and display utilities."""

import time
from typing import List, Dict, Any
from datetime import datetime
from rich.table import Table
from rich.console import Console
from rich.bar import Bar

console = Console()


class MetricsCollector:
    """Collect and display metrics for agent execution."""

    def __init__(self):
        self.metrics = {
            "responses": 0,
            "tokens_used": 0,
            "latency_ms": [],
            "judge_scores": [],
            "iterations": [],
            "timestamps": []
        }

    def record_response(
        self,
        tokens: int = 0,
        latency_ms: float = 0,
        judge_score: float = None,
        iterations: int = 0
    ):
        """Record a single response execution."""
        self.metrics["responses"] += 1
        self.metrics["tokens_used"] += tokens
        self.metrics["latency_ms"].append(latency_ms)
        self.metrics["timestamps"].append(datetime.now())

        if judge_score is not None:
            self.metrics["judge_scores"].append(judge_score)

        if iterations > 0:
            self.metrics["iterations"].append(iterations)

    def get_summary(self) -> Dict[str, Any]:
        """Get summary statistics."""
        import numpy as np

        return {
            "total_responses": self.metrics["responses"],
            "total_tokens": self.metrics["tokens_used"],
            "avg_latency_ms": np.mean(self.metrics["latency_ms"]) if self.metrics["latency_ms"] else 0,
            "max_latency_ms": max(self.metrics["latency_ms"]) if self.metrics["latency_ms"] else 0,
            "avg_judge_score": np.mean(self.metrics["judge_scores"]) if self.metrics["judge_scores"] else 0,
            "avg_iterations": np.mean(self.metrics["iterations"]) if self.metrics["iterations"] else 0,
        }

    def display_metrics_table(self):
        """Display metrics as a formatted table."""
        summary = self.get_summary()

        table = Table(title="Execution Metrics", show_header=True, header_style="bold cyan")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")

        table.add_row("Total Responses", str(summary["total_responses"]))
        table.add_row("Total Tokens Used", str(summary["total_tokens"]))
        table.add_row("Average Latency", f"{summary['avg_latency_ms']:.2f}ms")
        table.add_row("Max Latency", f"{summary['max_latency_ms']:.2f}ms")

        if summary["avg_judge_score"] > 0:
            table.add_row("Average Judge Score", f"{summary['avg_judge_score']:.2f}/1.0")

        if summary["avg_iterations"] > 0:
            table.add_row("Average Iterations", f"{summary['avg_iterations']:.2f}")

        console.print(table)

    def display_progress_bar(self, label: str, current: float, total: float, width: int = 30):
        """Display a progress bar."""
        bar = Bar(size=total, begin=0, end=total, width=width)
        console.print(f"{label}: {bar}")

    def reset(self):
        """Reset all metrics."""
        self.metrics = {
            "responses": 0,
            "tokens_used": 0,
            "latency_ms": [],
            "judge_scores": [],
            "iterations": [],
            "timestamps": []
        }
