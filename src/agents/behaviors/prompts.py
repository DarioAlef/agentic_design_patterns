"""Analysis Prompts: Templates centralizados para prompts."""


class AnalysisPrompts:
    """Centralized prompt templates for code analysis."""

    # Reasoning Agent Prompts
    REASONING_BASE = "{context}\n\nInstruction: {instruction}\n\nProvide a concise, structured analysis:"
    
    REASONING_STEPS = [
        ("Initial Analysis", "Analyze the code structure and identify components"),
        ("Security Analysis", "Identify security vulnerabilities and risks"),
        ("Performance Analysis", "Identify performance issues and inefficiencies"),
        ("Correctness Analysis", "Identify logical errors and bugs"),
        ("Recommendations", "Provide concrete recommendations for fixes and improvements")
    ]

    # Reasoning Agent Prompts (Short instructions)
    REASONING_INITIAL = REASONING_STEPS[0][1]
    REASONING_SECURITY = REASONING_STEPS[1][1]
    REASONING_PERFORMANCE = REASONING_STEPS[2][1]
    REASONING_CORRECTNESS = REASONING_STEPS[3][1]
    REASONING_RECOMMENDATIONS = REASONING_STEPS[4][1]

    # Learning Agent Prompts
    LEARNING_BASE = "Analyze this Python code:\n\n{code}\n\n{focus}\nProvide a structured analysis:"

    # Evaluation Agent Prompts
    EVALUATION_ANALYSIS = (
        "Analyze this Python code for bugs, security issues, and performance problems:\n\n"
        "{code}\n\n"
        "Provide a comprehensive analysis with specific examples:"
    )

    EVALUATION_JUDGE = """You are a code review expert. Evaluate the quality of this code analysis.

Original Code:
{code}

Analysis:
{analysis}

{ground_truth}

Rate the analysis on these dimensions (0-10 scale):
1. Completeness: Did it find all major issues?
2. Accuracy: Are the identified issues correct?
3. Clarity: Is the explanation clear and well-structured?
4. Actionability: Are recommendations concrete and useful?

Respond in JSON format:
{{
    "completeness": <score>,
    "accuracy": <score>,
    "clarity": <score>,
    "actionability": <score>,
    "feedback": "<brief feedback>"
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
