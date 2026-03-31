"""Learning and Adaptation Pattern: Feedback-driven behavioral adjustment."""

import time
from typing import Dict, Any, List
from src.base_agent import BaseAgent
from src.config import groq_client, GROQ_MODEL, MAX_TOKENS
from rich.panel import Panel
from rich.console import Console
from rich.table import Table

console = Console()


class LearningAgent(BaseAgent):
    """Agent that learns from feedback and adapts its analysis approach."""

    def __init__(self):
        super().__init__(groq_client, name="LearningAgent")
        self.knowledge_base = {}  # Store successful strategies
        self.feedback_history = []
        self.exploration_rate = 0.6  # Start with 60% exploration

    def run(self, code_snippet: str, interactive: bool = True) -> Dict[str, Any]:
        """
        Analyze code with learning capability.

        Args:
            code_snippet: Python code to analyze
            interactive: Whether to ask for user feedback

        Returns:
            Dictionary with analysis and learning state
        """
        start_time = time.time()

        console.print("\n[bold cyan]Starting Learning-based Code Analysis[/bold cyan]\n")

        # Determine analysis strategy based on knowledge base
        strategy = self._select_strategy(code_snippet)
        self.log_step("Strategy", f"Using strategy: {strategy['name']}")

        # Perform analysis using selected strategy
        analysis = self._analyze_with_strategy(code_snippet, strategy)

        elapsed_time = time.time() - start_time

        result = {
            "pattern": "Learning and Adaptation",
            "analysis": analysis,
            "strategy_used": strategy,
            "exploration_rate": self.exploration_rate,
            "execution_time_seconds": elapsed_time,
            "feedback_ready": interactive
        }

        # Interactive learning: ask for feedback
        if interactive:
            feedback_score = self._request_feedback()
            self._learn_from_feedback(code_snippet, strategy, feedback_score)
            result["feedback_score"] = feedback_score
            result["learning_updated"] = True

        self._display_summary(result)
        return result

    def _select_strategy(self, code_snippet: str) -> Dict[str, Any]:
        """
        Select analysis strategy based on learning history.

        Returns:
            Strategy dictionary with name and description
        """
        import random

        strategies = [
            {
                "name": "Security-First",
                "description": "Prioritize security vulnerabilities",
                "focus": "security"
            },
            {
                "name": "Performance-First",
                "description": "Prioritize performance issues",
                "focus": "performance"
            },
            {
                "name": "Completeness",
                "description": "Balanced analysis of all aspects",
                "focus": "complete"
            }
        ]

        # Use knowledge base if available
        if code_snippet[:50] in self.knowledge_base:
            return self.knowledge_base[code_snippet[:50]]["best_strategy"]

        # Otherwise, choose based on exploration rate
        if random.random() < self.exploration_rate:
            return random.choice(strategies)
        else:
            return strategies[2]  # Default to completeness

    def _analyze_with_strategy(self, code_snippet: str, strategy: Dict[str, Any]) -> str:
        """
        Analyze code using the selected strategy.

        Args:
            code_snippet: The code to analyze
            strategy: The strategy to use

        Returns:
            Analysis result
        """
        self.log_step("Analysis", f"Analyzing with {strategy['name']} strategy")

        focus_prompt = f"Focus on {strategy['description']}."

        try:
            response = groq_client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[{
                    "role": "user",
                    "content": f"Analyze this Python code:\n\n{code_snippet}\n\n{focus_prompt}\nProvide a structured analysis:"
                }],
                max_tokens=MAX_TOKENS,
                temperature=0.3
            )
            return response.choices[0].message.content
        except Exception as e:
            error_msg = f"Error during analysis: {str(e)}"
            self.logger.error(error_msg)
            return error_msg

    def _request_feedback(self) -> float:
        """
        Request user feedback on the analysis quality.

        Returns:
            Score from 0.0 to 1.0
        """
        console.print("\n[bold yellow]Provide feedback on analysis quality[/bold yellow]")
        console.print("Rate from 1-10 (1=poor, 10=excellent): ", end="")

        try:
            score_input = input().strip()
            score = float(score_input) / 10.0
            return max(0.0, min(1.0, score))  # Clamp between 0 and 1
        except ValueError:
            console.print("[red]Invalid input, assuming neutral feedback (0.5)[/red]")
            return 0.5

    def _learn_from_feedback(self, code_snippet: str, strategy: Dict[str, Any], score: float):
        """
        Update learning state based on feedback.

        Args:
            code_snippet: The code that was analyzed
            strategy: The strategy that was used
            score: The feedback score (0-1)
        """
        code_key = code_snippet[:50]

        # Store feedback
        self.feedback_history.append({
            "code": code_key,
            "strategy": strategy["name"],
            "score": score,
            "timestamp": time.time()
        })

        # Update knowledge base
        if code_key not in self.knowledge_base:
            self.knowledge_base[code_key] = {
                "best_strategy": strategy,
                "scores": [],
                "avg_score": 0
            }

        self.knowledge_base[code_key]["scores"].append(score)
        self.knowledge_base[code_key]["avg_score"] = sum(
            self.knowledge_base[code_key]["scores"]
        ) / len(self.knowledge_base[code_key]["scores"])

        # Adjust exploration rate
        if score > 0.7:
            self.exploration_rate = max(0.1, self.exploration_rate * 0.95)  # Exploit more
            self.logger.success("Good feedback - reducing exploration")
        else:
            self.exploration_rate = min(0.9, self.exploration_rate * 1.05)  # Explore more
            self.logger.warning("Negative feedback - increasing exploration")

    def _display_summary(self, result: Dict[str, Any]):
        """Display execution summary."""
        table = Table(title="Learning Agent Summary", show_header=True, header_style="bold cyan")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")

        table.add_row("Pattern", result["pattern"])
        table.add_row("Strategy Used", result["strategy_used"]["name"])
        table.add_row("Exploration Rate", f"{result['exploration_rate']:.1%}")
        table.add_row("Execution Time", f"{result['execution_time_seconds']:.2f}s")

        if "feedback_score" in result:
            table.add_row("Feedback Score", f"{result['feedback_score']:.1%}")

        table.add_row("Knowledge Base Size", str(len(self.knowledge_base)))

        console.print(table)

    def get_learning_stats(self) -> Dict[str, Any]:
        """Get statistics about the learning progress."""
        return {
            "strategies_learned": len(self.knowledge_base),
            "total_feedback_received": len(self.feedback_history),
            "current_exploration_rate": self.exploration_rate,
            "feedback_history": self.feedback_history
        }
