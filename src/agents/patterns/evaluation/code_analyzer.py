"""Code Analyzer: Análise de código simples."""

from src.providers.llm_client import LLMClient
from src.agents.behaviors.prompts import AnalysisPrompts


class CodeAnalyzer:
    """Analyzes code for issues."""

    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def analyze(self, code_snippet: str) -> str:
        """
        Analyze code for bugs, security issues, and performance problems.

        Args:
            code_snippet: Python code to analyze

        Returns:
            Analysis result as string
        """
        prompt = AnalysisPrompts.get_evaluation_analysis_prompt(code_snippet)

        try:
            response = self.llm_client.call(
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500
            )
            return response
        except Exception as e:
            return f"Analysis error: {str(e)}"
