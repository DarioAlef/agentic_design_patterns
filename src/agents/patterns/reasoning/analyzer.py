"""Code Analyzer: Lógica pura de análise de código em 5 etapas."""

import time
from src.providers.llm_client import LLMClient
from src.agents.behaviors.prompts import AnalysisPrompts


class CodeAnalyzer:
    """Performs 5-step code analysis without display logic."""

    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client
        self.code_snippet = None
        self.steps_data = []

    def analyze(self, code_snippet: str) -> dict:
        """
        Analyze code through 5 sequential steps.

        Args:
            code_snippet: Python code to analyze

        Returns:
            Dict with all steps and results
        """
        self.code_snippet = code_snippet
        self.steps_data = []
        start_time = time.time()

        # Execute 5 analysis steps sequentially
        context = code_snippet
        analyses = {}

        for step_num, (step_name, instruction) in enumerate(AnalysisPrompts.REASONING_STEPS, 1):
            # Create enhanced context with previous analyses
            if analyses:
                prev_analyses = "\n".join(
                    [f"{name}: {result}" for name, result in analyses.items()]
                )
                context = f"{code_snippet}\n\nPrevious analyses:\n{prev_analyses}"

            # Perform thinking step
            result = self._think_step(context, instruction)
            analyses[step_name] = result

            # Store step data
            self.steps_data.append({
                "step": step_num,
                "name": step_name,
                "thinking": result
            })

        elapsed_time = time.time() - start_time

        return {
            "pattern": "Reasoning (ReAct)",
            "steps": self.steps_data,
            "total_iterations": len(self.steps_data),
            "execution_time_seconds": elapsed_time,
            "final_analysis": analyses
        }

    def _think_step(self, context: str, instruction: str) -> str:
        """Execute a single thinking step via LLM."""
        prompt = AnalysisPrompts.get_reasoning_prompt(context, instruction)

        try:
            response = self.llm_client.call(
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500
            )
            return response
        except Exception as e:
            return f"Error in thinking step: {str(e)}"
