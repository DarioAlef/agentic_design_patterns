"""Base class for all agentic design patterns."""

from abc import ABC, abstractmethod
from typing import Dict, Any
from src.utils.logger import Logger


class BaseAgent(ABC):
    """Abstract base class for all agentic design patterns."""

    def __init__(self, groq_client, name: str = "BaseAgent"):
        self.groq_client = groq_client
        self.name = name
        self.logger = Logger(name)
        self.execution_history = []

    @abstractmethod
    def run(self, task: str, *args, **kwargs) -> Dict[str, Any]:
        """
        Execute the agent on a given task.

        Args:
            task: The task/input to process
            *args: Additional positional arguments
            **kwargs: Additional keyword arguments

        Returns:
            Dictionary containing results and metadata
        """
        pass

    def log_step(self, step_name: str, content: str):
        """Log an execution step."""
        self.logger.log(f"[{step_name}] {content}")
        self.execution_history.append({
            "step": step_name,
            "content": content
        })

    def get_history(self):
        """Get the execution history."""
        return self.execution_history

    def clear_history(self):
        """Clear the execution history."""
        self.execution_history = []
