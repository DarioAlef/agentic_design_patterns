"""Learning Agent: Orquestrador do padrão de Aprendizado."""

import time
from src.agents.base_agent import BaseAgent
from src.providers.llm_client import LLMClient
from src.agents.behaviors.prompts import AnalysisPrompts
from src.agents.patterns.learning.strategy_manager import StrategyManager
from src.agents.patterns.learning.feedback_processor import FeedbackProcessor
from src.display.learning_display import LearningDisplay
from src.config import groq_client, GROQ_MODEL


class LearningAgent(BaseAgent):
    """Agent that learns from feedback and adapts its analysis approach."""

    def __init__(self):
        super().__init__(groq_client, name="LearningAgent")
        self.llm_client = LLMClient(groq_client, GROQ_MODEL, verbose=False)
        self.strategy_manager = StrategyManager()
        self.feedback_processor = FeedbackProcessor()
        self.display = LearningDisplay()
        self.last_task_key = None
        self.last_strategy = None
        self.last_analysis = None

    def run(self, code_snippet: str, interactive: bool = True) -> dict:
        """
        Analyze code with learning capability.

        Args:
            code_snippet: Python code to analyze
            interactive: Whether to ask for user feedback

        Returns:
            Dictionary with analysis and learning state
        """
        start_time = time.time()

        # Generate task key
        task_key = code_snippet[:50]
        self.last_task_key = task_key

        # Select strategy
        strategy = self.strategy_manager.select_strategy(task_key)
        self.last_strategy = strategy
        self.display.display_strategy_selected(strategy.name, strategy.description)

        # Perform analysis
        analysis = self._analyze_with_strategy(code_snippet, strategy)
        self.last_analysis = analysis
        self.display.display_analysis(analysis)

        elapsed_time = time.time() - start_time

        result = {
            "pattern": "Learning and Adaptation",
            "analysis": analysis,
            "strategy_used": {"name": strategy.name, "description": strategy.description},
            "exploration_rate": self.strategy_manager.exploration_rate,
            "execution_time_seconds": elapsed_time,
            "feedback_ready": interactive,
            "knowledge_base": self.strategy_manager.knowledge_base
        }

        # Interactive learning: ask for feedback
        if interactive:
            feedback_score = self.feedback_processor.request_feedback()
            self._learn_from_feedback(task_key, strategy, feedback_score)
            result["feedback_score"] = feedback_score
            result["learning_updated"] = True

        self.display.display_summary(result)
        return result

    def _analyze_with_strategy(self, code_snippet: str, strategy: object) -> str:
        """Analyze code using the selected strategy."""
        prompt = AnalysisPrompts.get_learning_prompt(code_snippet, strategy)

        try:
            response = self.llm_client.call(
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500
            )
            return response
        except Exception as e:
            error_msg = f"Error during analysis: {str(e)}"
            self.logger.error(error_msg)
            return error_msg

    def _learn_from_feedback(self, task_key: str, strategy: object, score: float):
        """Learn from user feedback."""
        # Update strategy manager knowledge base
        self.strategy_manager.update_knowledge_base(task_key, strategy, score)

        # Process feedback and adjust exploration rate
        adjustment = self.feedback_processor.process_feedback(
            score,
            self.strategy_manager.exploration_rate
        )

        # Apply new exploration rate
        self.strategy_manager.exploration_rate = adjustment["new_exploration_rate"]

        # Display feedback result
        self.display.display_feedback_result(score, adjustment["improved"])

    def get_learning_stats(self) -> dict:
        """Get statistics about the learning progress."""
        strategy_stats = self.strategy_manager.get_stats()
        feedback_stats = self.feedback_processor.get_stats()

        return {
            "strategies_learned": strategy_stats["strategies_learned"],
            "total_feedback_received": feedback_stats["total_feedback"],
            "current_exploration_rate": strategy_stats["exploration_rate"],
            "feedback_history": feedback_stats["feedback_history"]
        }
