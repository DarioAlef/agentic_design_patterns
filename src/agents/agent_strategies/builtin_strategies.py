"""Built-in Strategies: 3 estratégias padrão extensíveis."""

from src.agents.agent_strategies.base_strategy import Strategy


class SecurityFirstStrategy(Strategy):
    """Estratégia focada em vulnerabilidades de segurança."""

    def __init__(self):
        super().__init__(
            name="Segurança em Primeiro Lugar",
            description="Priorize vulnerabilidades de segurança e riscos",
            focus="security"
        )

    def get_prompt_enhancement(self) -> str:
        return (
            "FOCO EM: Vulnerabilidades de segurança, vazamento de dados, ataques de injeção, "
            "autenticação insegura, operações perigosas. Priorize problemas de segurança."
        )


class PerformanceFirstStrategy(Strategy):
    """Estratégia focada em problemas de performance."""

    def __init__(self):
        super().__init__(
            name="Performance em Primeiro Lugar",
            description="Priorize problemas de performance e ineficiências",
            focus="performance"
        )

    def get_prompt_enhancement(self) -> str:
        return (
            "FOCO EM: Gargalos de performance, algoritmos O(n²), consultas ineficientes, "
            "vazamento de memória, loops desnecessários. Priorize oportunidades de otimização."
        )


class CompletenessStrategy(Strategy):
    """Estratégia balanceada cobrindo todos os aspectos."""

    def __init__(self):
        super().__init__(
            name="Completude",
            description="Análise balanceada cobrindo todos os aspectos igualmente",
            focus="complete"
        )

    def get_prompt_enhancement(self) -> str:
        return (
            "ANALISE: Todos os aspectos igualmente - segurança, performance, correção, estilo. "
            "Forneça feedback abrangente sobre bugs, vulnerabilidades e melhorias."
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
