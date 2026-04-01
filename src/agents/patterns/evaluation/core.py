"""Evaluation Agent: Orquestrador do padrão de Avaliação."""

import time
from src.agents.base_agent import BaseAgent
from src.providers.llm_client import LLMClient
from src.agents.patterns.evaluation.code_analyzer import CodeAnalyzer
from src.agents.patterns.evaluation.judge import LLMJudge
from src.display.evaluation_display import EvaluationDisplay
from src.utils.metrics import MetricsCollector
from src.config import groq_client, GROQ_MODEL


class EvaluationAgent(BaseAgent):
    """Agent that evaluates code analysis using LLM-as-a-Judge."""

    def __init__(self):
        super().__init__(groq_client, name="EvaluationAgent")
        self.llm_client = LLMClient(groq_client, GROQ_MODEL, verbose=False)
        self.analyzer = CodeAnalyzer(self.llm_client)
        self.judge = LLMJudge(self.llm_client)
        self.display = EvaluationDisplay()
        self.metrics = MetricsCollector()
        self.evaluations = []

    def run(self, code_snippet: str, ground_truth: str = None) -> dict:
        """
        Analyze code and evaluate quality with LLM-as-a-Judge.

        Args:
            code_snippet: Python code to analyze
            ground_truth: Optional expected issues

        Returns:
            Dictionary with analysis and evaluation
        """
        start_time = time.time()

        # Step 1: Analyze code
        self.log_step("Analysis", "Analyzing code")
        analysis = self.analyzer.analyze(code_snippet)

        elapsed = time.time() - start_time

        # Step 2: Judge the analysis
        self.log_step("Evaluation", "Evaluating with LLM-as-a-Judge")
        judge_scores = self.judge.evaluate(code_snippet, analysis, ground_truth)

        # Step 3: Record metrics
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
        self.display.display_evaluation_scores(judge_scores)
        self.display.display_execution_metrics(result)

        return result

    def display_aggregated_metrics(self):
        """Display metrics aggregated across all evaluations."""
        self.display.display_aggregated_metrics(
            self.metrics.get_summary(),
            self.evaluations
        )
