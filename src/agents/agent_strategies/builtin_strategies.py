"""Built-in Strategies: 3 estratégias padrão extensíveis."""

from src.agents.agent_strategies.base_strategy import Strategy


class SecurityFirstStrategy(Strategy):
    """Strategy focused on security vulnerabilities."""

    def __init__(self):
        super().__init__(
            name="Security-First",
            description="Prioritize security vulnerabilities and risks",
            focus="security"
        )

    def get_prompt_enhancement(self) -> str:
        return (
            "FOCUS ON: Security vulnerabilities, data leaks, injection attacks, "
            "insecure authentication, unsafe operations. Prioritize security issues."
        )


class PerformanceFirstStrategy(Strategy):
    """Strategy focused on performance issues."""

    def __init__(self):
        super().__init__(
            name="Performance-First",
            description="Prioritize performance issues and inefficiencies",
            focus="performance"
        )

    def get_prompt_enhancement(self) -> str:
        return (
            "FOCUS ON: Performance bottlenecks, O(n²) algorithms, inefficient queries, "
            "memory leaks, unnecessary loops. Prioritize optimization opportunities."
        )


class CompletenessStrategy(Strategy):
    """Balanced strategy covering all aspects."""

    def __init__(self):
        super().__init__(
            name="Completeness",
            description="Balanced analysis covering all aspects equally",
            focus="complete"
        )

    def get_prompt_enhancement(self) -> str:
        return (
            "ANALYZE: All aspects equally - security, performance, correctness, style. "
            "Provide comprehensive feedback on bugs, vulnerabilities, and improvements."
        )


class BuiltinStrategies:
    """Manager for built-in strategies."""

    _strategies = [
        SecurityFirstStrategy(),
        PerformanceFirstStrategy(),
        CompletenessStrategy()
    ]

    @classmethod
    def all(cls) -> list:
        """Get all built-in strategies."""
        return cls._strategies

    @classmethod
    def by_focus(cls, focus: str) -> Strategy:
        """Get strategy by focus area."""
        for strategy in cls._strategies:
            if strategy.focus == focus:
                return strategy
        return cls._strategies[2]  # Default to Completeness

    @classmethod
    def add(cls, strategy: Strategy):
        """Add custom strategy (extensibility)."""
        cls._strategies.append(strategy)
