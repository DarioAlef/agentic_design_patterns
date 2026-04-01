"""Reasoning Agent: Orquestrador do padrão ReAct."""

from src.agents.base_agent import BaseAgent
from src.providers.llm_client import LLMClient
from src.agents.patterns.reasoning.analyzer import CodeAnalyzer
from src.display.reasoning_display import ReasoningDisplay
from src.config import groq_client, GROQ_MODEL


class ReasoningAgent(BaseAgent):
    """ReAct Pattern: Think -> Act -> Observe -> Think Again."""

    def __init__(self):
        super().__init__(groq_client, name="ReasoningAgent")
        self.llm_client = LLMClient(groq_client, GROQ_MODEL, verbose=False)
        self.analyzer = CodeAnalyzer(self.llm_client)
        self.display = ReasoningDisplay()

    def run(self, code_snippet: str) -> dict:
        """
        Analyze code using ReAct pattern.

        Args:
            code_snippet: Python code to analyze

        Returns:
            Dictionary with analysis results
        """
        # Perform analysis
        result = self.analyzer.analyze(code_snippet)

        # Display results
        self.display.display_all_steps(result["steps"])
        self.display.display_summary(result)

        # Log for history
        self.log_step("Analysis", "ReAct analysis completed")

        return result
