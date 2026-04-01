"""Base Strategy: Interface abstrata para estratégias extensíveis."""

from abc import ABC, abstractmethod


class Strategy(ABC):
    """Abstract base class for analysis strategies."""

    def __init__(self, name: str, description: str, focus: str):
        """
        Initialize strategy.

        Args:
            name: Nome da estratégia
            description: Descrição do que a estratégia faz
            focus: Tipo de foco (security, performance, complete, etc)
        """
        self.name = name
        self.description = description
        self.focus = focus

    @abstractmethod
    def get_prompt_enhancement(self) -> str:
        """
        Get the prompt enhancement for this strategy.

        Returns:
            String com instrução a adicionar ao prompt
        """
        pass

    def __repr__(self):
        return f"Strategy(name='{self.name}', focus='{self.focus}')"
