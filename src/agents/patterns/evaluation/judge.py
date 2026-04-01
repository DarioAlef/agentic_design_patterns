"""LLM Judge: Avalia qualidade da análise usando outro LLM."""

from src.providers.llm_client import LLMClient
from src.parsers.response_parser import ResponseParser
from src.agents.behaviors.prompts import AnalysisPrompts


class LLMJudge:
    """Uses another LLM to evaluate analysis quality."""

    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client
        self.parser = ResponseParser()

    def evaluate(self, code: str, analysis: str, ground_truth: str = None) -> dict:
        """
        Evaluate code analysis quality using LLM-as-a-Judge.

        Args:
            code: Original code
            analysis: Generated analysis
            ground_truth: Optional expected issues

        Returns:
            Dict with evaluation scores
        """
        judge_prompt = AnalysisPrompts.get_judge_prompt(code, analysis, ground_truth)

        try:
            response = self.llm_client.call(
                messages=[{"role": "user", "content": judge_prompt}],
                max_tokens=300
            )

            # Parse judge response
            scores = self.parser.parse_judge_scores(response)
            return scores

        except Exception as e:
            error_msg = f"Judge evaluation error: {str(e)}"
            return {
                "completeness": 0.5,
                "accuracy": 0.5,
                "clarity": 0.5,
                "actionability": 0.5,
                "overall_score": 0.5,
                "feedback": error_msg
            }

    def _build_judge_prompt(self, code: str, analysis: str, ground_truth: str = None) -> str:
        """Build the judge evaluation prompt (delegated to AnalysisPrompts)."""
        return AnalysisPrompts.get_judge_prompt(code, analysis, ground_truth)
