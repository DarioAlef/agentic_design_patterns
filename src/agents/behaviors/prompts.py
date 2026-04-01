"""Analysis Prompts: Templates centralizados para prompts em português do Brasil."""


class AnalysisPrompts:
    """Templates centralizados de prompts para análise de código."""

    # Reasoning Agent Prompts (ReAct)
    REASONING_BASE = "{context}\n\nInstrução: {instruction}\n\nForneça uma análise concisa e estruturada usando APENAS bullet points. Sem tabelas, sem formatação de markdown complexa. Texto simples e legível."

    REASONING_STEPS = [
        ("Análise Inicial", "Analise a estrutura do código e identifique os componentes principais. Formato: bullet points claros, sem tabelas."),
        ("Análise de Segurança", "Identifique vulnerabilidades de segurança e riscos. Para cada problema encontrado, descreva: O problema, Por que é perigoso, Como corrigir. Formato: bullet points simples."),
        ("Análise de Performance", "Identifique problemas de performance e ineficiências. Para cada problema: O que é lento, Por que prejudica, Solução recomendada. Formato: texto estruturado, sem tabelas."),
        ("Análise de Correção", "Identifique erros lógicos e bugs no código. Liste cada bug com: O que é, Por que é um problema, Como corrigir. Formato: bullet points claros."),
        ("Recomendações", "Forneça recomendações concretas e práticas. Para cada correção recomendada: O que corrigir, Por que é importante, Código corrigido (snippet). Formato: texto simples e legível.")
    ]

    # Reasoning Agent Prompts (Short instructions)
    REASONING_INITIAL = REASONING_STEPS[0][1]
    REASONING_SECURITY = REASONING_STEPS[1][1]
    REASONING_PERFORMANCE = REASONING_STEPS[2][1]
    REASONING_CORRECTNESS = REASONING_STEPS[3][1]
    REASONING_RECOMMENDATIONS = REASONING_STEPS[4][1]

    # Learning Agent Prompts
    LEARNING_BASE = "Analise este código Python:\n\n{code}\n\n{focus}\n\nForneça uma análise clara e legível usando APENAS bullet points. Sem tabelas. Responda de forma direta e objetiva."

    # Evaluation Agent Prompts
    EVALUATION_ANALYSIS = (
        "Analise este código Python procurando por bugs, problemas de segurança e problemas de performance:\n\n"
        "{code}\n\n"
        "Forneça uma análise clara usando apenas bullet points. Sem tabelas ou formatação complexa. Seja direto e objetivo."
    )

    EVALUATION_JUDGE = """Você é um especialista em revisão de código. Avalie a qualidade desta análise de código.

Código Original:
{code}

Análise:
{analysis}

{ground_truth}

INSTRUÇÕES CRÍTICAS:
1. Avalie APENAS nestas dimensões (escala 0-10):
   - Completude: Encontrou todos os problemas principais? (0=nenhum, 10=todos)
   - Precisão: Os problemas identificados estão corretos? (0=todos errados, 10=todos corretos)
   - Clareza: A explicação é clara e bem estruturada? (0=confusa, 10=excelente)
   - Acionabilidade: As recomendações são concretas e úteis? (0=vaga, 10=prática)

2. RETORNE APENAS O JSON ABAIXO, SEM NENHUM OUTRO TEXTO:

{{
    "completude": <número 0-10>,
    "precisao": <número 0-10>,
    "clareza": <número 0-10>,
    "acionabilidade": <número 0-10>,
    "feedback": "<comentário breve sobre a qualidade>"
}}

EXEMPLO DE RESPOSTA CORRETA:
{{
    "completude": 8,
    "precisao": 9,
    "clareza": 7,
    "acionabilidade": 8,
    "feedback": "Análise bem estruturada, encontrou a maioria dos problemas"
}}
"""

    @staticmethod
    def get_reasoning_prompt(context: str, instruction: str) -> str:
        """Build reasoning agent step prompt."""
        return AnalysisPrompts.REASONING_BASE.format(
            context=context,
            instruction=instruction
        )

    @staticmethod
    def get_learning_prompt(code: str, strategy: object) -> str:
        """Build learning agent prompt with strategy enhancement."""
        focus = strategy.get_prompt_enhancement()
        return AnalysisPrompts.LEARNING_BASE.format(code=code, focus=focus)

    @staticmethod
    def get_evaluation_analysis_prompt(code: str) -> str:
        """Get evaluation analysis prompt."""
        return AnalysisPrompts.EVALUATION_ANALYSIS.format(code=code)

    @staticmethod
    def get_judge_prompt(code: str, analysis: str, ground_truth: str = None) -> str:
        """Get judge evaluation prompt."""
        ground_truth_str = f"Expected Issues: {ground_truth}" if ground_truth else ""
        return AnalysisPrompts.EVALUATION_JUDGE.format(
            code=code,
            analysis=analysis,
            ground_truth=ground_truth_str
        )
