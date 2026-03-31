"""Evaluation and Monitoring Pattern: LLM-as-a-Judge quality assessment."""

import time
import json
import re
from typing import Dict, Any, List
from src.base_agent import BaseAgent
from src.config import groq_client, GROQ_MODEL, MAX_TOKENS
from src.utils.metrics import MetricsCollector
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


class EvaluationAgent(BaseAgent):
    """Agent that evaluates its own output using another LLM as a judge."""

    def __init__(self):
        super().__init__(groq_client, name="EvaluationAgent")
        self.metrics = MetricsCollector()
        self.evaluations = []

    def run(self, code_snippet: str, ground_truth: str = None) -> Dict[str, Any]:
        """
        Analyze code and evaluate the analysis quality.

        Args:
            code_snippet: Python code to analyze
            ground_truth: Optional expected issues/solution

        Returns:
            Dictionary with analysis, evaluation scores, and metrics
        """
        start_time = time.time()

        console.print("\n[bold cyan]Starting Evaluation-based Code Analysis[/bold cyan]\n")

        # Step 1: Perform analysis
        self.log_step("Analysis", "Analyzing code")
        analysis = self._perform_analysis(code_snippet)

        elapsed = time.time() - start_time

        # Step 2: Judge the analysis
        self.log_step("Evaluation", "Evaluating analysis quality with LLM-as-a-Judge")
        judge_scores = self._evaluate_analysis(code_snippet, analysis, ground_truth)

        # Step 3: Calculate metrics
        tokens_estimate = len(code_snippet.split()) + len(analysis.split())
        self.metrics.record_response(
            tokens=tokens_estimate,
            latency_ms=elapsed * 1000,
            judge_score=judge_scores.get("overall_score", 0),
            iterations=1
        )

        result = {
            "pattern": "Evaluation and Monitoring",
            "code": code_snippet,
            "analysis": analysis,
            "judge_evaluation": judge_scores,
            "execution_time_seconds": elapsed,
            "tokens_estimated": tokens_estimate,
            "metrics_summary": self.metrics.get_summary()
        }

        self.evaluations.append(result)
        self._display_evaluation(result)
        return result

    def _perform_analysis(self, code_snippet: str) -> str:
        """
        Perform code analysis.

        Args:
            code_snippet: The code to analyze

        Returns:
            Analysis result
        """
        try:
            response = groq_client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[{
                    "role": "user",
                    "content": f"Analyze this Python code for bugs, security issues, and performance problems:\n\n{code_snippet}\n\nProvide a comprehensive analysis with specific examples:"
                }],
                max_tokens=MAX_TOKENS,
                temperature=0.3
            )
            return response.choices[0].message.content
        except Exception as e:
            error_msg = f"Analysis error: {str(e)}"
            self.logger.error(error_msg)
            return error_msg

    def _evaluate_analysis(self, code: str, analysis: str, ground_truth: str = None) -> Dict[str, Any]:
        """
        Use another LLM as a judge to evaluate analysis quality.

        Args:
            code: The original code
            analysis: The generated analysis
            ground_truth: Optional expected issues

        Returns:
            Evaluation scores dictionary
        """
        judge_prompt = f"""
        You are a code review expert. Evaluate the quality of this code analysis.

        Original Code:
        {code}

        Analysis:
        {analysis}

        {f"Expected Issues: {ground_truth}" if ground_truth else ""}

        Rate the analysis on these dimensions (0-10 scale):
        1. Completeness: Did it find all major issues?
        2. Accuracy: Are the identified issues correct?
        3. Clarity: Is the explanation clear and well-structured?
        4. Actionability: Are recommendations concrete and useful?

        Respond in JSON format:
        {{
            "completeness": <score>,
            "accuracy": <score>,
            "clarity": <score>,
            "actionability": <score>,
            "feedback": "<brief feedback>"
        }}
        """

        try:
            response = groq_client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[{"role": "user", "content": judge_prompt}],
                max_tokens=300,
                temperature=0.3
            )

            content = response.choices[0].message.content

            # Try to extract JSON
            try:
                # Look for JSON in the response
                json_match = re.search(r'\{.*\}', content, re.DOTALL)
                if json_match:
                    scores_json = json.loads(json_match.group())
                else:
                    # Fallback if no JSON found
                    scores_json = {
                        "completeness": 5,
                        "accuracy": 5,
                        "clarity": 5,
                        "actionability": 5,
                        "feedback": content
                    }
            except json.JSONDecodeError:
                scores_json = {
                    "completeness": 5,
                    "accuracy": 5,
                    "clarity": 5,
                    "actionability": 5,
                    "feedback": content
                }

            # Calculate overall score (0-1)
            scores_list = [
                scores_json.get("completeness", 5),
                scores_json.get("accuracy", 5),
                scores_json.get("clarity", 5),
                scores_json.get("actionability", 5)
            ]
            overall = sum(scores_list) / (len(scores_list) * 10)

            return {
                "completeness": scores_json.get("completeness", 5) / 10,
                "accuracy": scores_json.get("accuracy", 5) / 10,
                "clarity": scores_json.get("clarity", 5) / 10,
                "actionability": scores_json.get("actionability", 5) / 10,
                "overall_score": overall,
                "feedback": scores_json.get("feedback", "")
            }

        except Exception as e:
            error_msg = f"Judge evaluation error: {str(e)}"
            self.logger.error(error_msg)
            return {
                "completeness": 0.5,
                "accuracy": 0.5,
                "clarity": 0.5,
                "actionability": 0.5,
                "overall_score": 0.5,
                "feedback": error_msg
            }

    def _display_evaluation(self, result: Dict[str, Any]):
        """Display evaluation results."""
        scores = result["judge_evaluation"]

        # Create scores table
        table = Table(title="Code Analysis Evaluation", show_header=True, header_style="bold cyan")
        table.add_column("Criterion", style="cyan")
        table.add_column("Score", style="green")
        table.add_column("Bar", style="magenta")

        def score_bar(score):
            filled = int(score * 10)
            return "█" * filled + "░" * (10 - filled)

        table.add_row("Completeness", f"{scores['completeness']:.2f}", score_bar(scores['completeness']))
        table.add_row("Accuracy", f"{scores['accuracy']:.2f}", score_bar(scores['accuracy']))
        table.add_row("Clarity", f"{scores['clarity']:.2f}", score_bar(scores['clarity']))
        table.add_row("Actionability", f"{scores['actionability']:.2f}", score_bar(scores['actionability']))
        table.add_row("[bold]Overall[/bold]", f"[bold]{scores['overall_score']:.2f}[/bold]",
                      f"[bold]{score_bar(scores['overall_score'])}[/bold]")

        console.print(table)

        # Metrics summary
        metrics_summary = result["metrics_summary"]
        metrics_table = Table(title="Execution Metrics", show_header=True, header_style="bold yellow")
        metrics_table.add_column("Metric", style="yellow")
        metrics_table.add_column("Value", style="green")

        metrics_table.add_row("Execution Time", f"{result['execution_time_seconds']:.2f}s")
        metrics_table.add_row("Tokens (est.)", str(result['tokens_estimated']))
        metrics_table.add_row("Total Responses", str(metrics_summary['total_responses']))
        metrics_table.add_row("Avg Judge Score", f"{metrics_summary['avg_judge_score']:.2f}")

        console.print(metrics_table)

    def display_aggregated_metrics(self):
        """Display aggregated metrics across all evaluations."""
        self.metrics.display_metrics_table()

        if self.evaluations:
            console.print("\n[bold cyan]Evaluation History[/bold cyan]")
            scores_table = Table(show_header=True, header_style="bold cyan")
            scores_table.add_column("ID", style="cyan")
            scores_table.add_column("Overall Score", style="green")
            scores_table.add_column("Completeness", style="magenta")
            scores_table.add_column("Accuracy", style="magenta")

            for idx, eval_result in enumerate(self.evaluations, 1):
                scores = eval_result["judge_evaluation"]
                scores_table.add_row(
                    str(idx),
                    f"{scores['overall_score']:.2f}",
                    f"{scores['completeness']:.2f}",
                    f"{scores['accuracy']:.2f}"
                )

            console.print(scores_table)
