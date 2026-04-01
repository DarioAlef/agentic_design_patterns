"""Strategy Manager: Gerencia seleção e armazenamento de estratégias."""

import random
from src.agents.agent_strategies.builtin_strategies import BuiltinStrategies
from src.utils.constants import INITIAL_EXPLORATION_RATE


class StrategyManager:
    """Manages strategy selection based on learning history."""

    def __init__(self):
        self.knowledge_base = {}
        self.exploration_rate = INITIAL_EXPLORATION_RATE
        self.strategies = BuiltinStrategies.all()

    def select_strategy(self, task_key: str) -> object:
        """
        Select strategy based on knowledge base and exploration rate.

        Args:
            task_key: Identifier for the task (e.g., code_snippet[:50])

        Returns:
            Strategy object
        """
        # Check if we have learned this task before
        if task_key in self.knowledge_base:
            return self.knowledge_base[task_key]["best_strategy"]

        # Otherwise choose based on exploration rate
        if random.random() < self.exploration_rate:
            # Explore: random strategy
            return random.choice(self.strategies)
        else:
            # Exploit: use Completeness strategy (safest choice)
            return BuiltinStrategies.by_focus("complete")

    def update_knowledge_base(self, task_key: str, strategy: object, score: float):
        """
        Update knowledge base with learned strategy performance.

        Args:
            task_key: Identifier for the task
            strategy: Strategy used
            score: Performance score (0-1)
        """
        if task_key not in self.knowledge_base:
            self.knowledge_base[task_key] = {
                "best_strategy": strategy,
                "scores": [],
                "avg_score": 0
            }

        self.knowledge_base[task_key]["scores"].append(score)
        scores_list = self.knowledge_base[task_key]["scores"]
        self.knowledge_base[task_key]["avg_score"] = sum(scores_list) / len(scores_list)

    def get_stats(self) -> dict:
        """Get strategy manager statistics."""
        return {
            "strategies_learned": len(self.knowledge_base),
            "exploration_rate": self.exploration_rate
        }
