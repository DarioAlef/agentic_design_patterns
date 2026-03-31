"""ReAct Pattern: Reasoning with iterative step-by-step analysis."""

import time
from typing import Dict, Any, List
from src.base_agent import BaseAgent
from src.config import groq_client, GROQ_MODEL, MAX_TOKENS
from rich.panel import Panel
from rich.console import Console

console = Console()


class ReasoningAgent(BaseAgent):
    """Agent that analyzes code using ReAct pattern (Think -> Act -> Observe -> Think)."""

    def __init__(self):
        super().__init__(groq_client, name="ReasoningAgent")
        self.max_iterations = 5
        self.reasoning_steps = []

    def run(self, code_snippet: str) -> Dict[str, Any]:
        """
        Analyze code step-by-step using ReAct pattern.

        Args:
            code_snippet: Python code to analyze

        Returns:
            Dictionary with analysis results and reasoning steps
        """
        self.reasoning_steps = []
        start_time = time.time()

        console.print("\n[bold cyan]Starting ReAct Code Analysis[/bold cyan]\n")

        # Step 1: Initial Analysis
        initial_analysis = self._think_step(
            code_snippet,
            "Analyze the code structure and identify components"
        )
        self.reasoning_steps.append({
            "step": 1,
            "name": "Initial Analysis",
            "thinking": initial_analysis
        })
        self._display_step(1, "Initial Analysis", initial_analysis)

        # Step 2: Security Analysis
        security_analysis = self._think_step(
            f"{code_snippet}\n\nPrevious analysis:\n{initial_analysis}",
            "Identify security vulnerabilities and risks"
        )
        self.reasoning_steps.append({
            "step": 2,
            "name": "Security Analysis",
            "thinking": security_analysis
        })
        self._display_step(2, "Security Vulnerabilities", security_analysis)

        # Step 3: Performance Analysis
        performance_analysis = self._think_step(
            f"{code_snippet}\n\nPrevious analyses:\n{initial_analysis}\n{security_analysis}",
            "Identify performance issues and inefficiencies"
        )
        self.reasoning_steps.append({
            "step": 3,
            "name": "Performance Analysis",
            "thinking": performance_analysis
        })
        self._display_step(3, "Performance Issues", performance_analysis)

        # Step 4: Correctness Analysis
        correctness_analysis = self._think_step(
            f"{code_snippet}\n\nPrevious analyses:\n{initial_analysis}\n{security_analysis}\n{performance_analysis}",
            "Identify logical errors and bugs"
        )
        self.reasoning_steps.append({
            "step": 4,
            "name": "Correctness Analysis",
            "thinking": correctness_analysis
        })
        self._display_step(4, "Logic Errors & Bugs", correctness_analysis)

        # Step 5: Recommendations
        recommendations = self._think_step(
            f"{code_snippet}\n\nAll previous analyses:\n{initial_analysis}\n{security_analysis}\n{performance_analysis}\n{correctness_analysis}",
            "Provide concrete recommendations for fixes and improvements"
        )
        self.reasoning_steps.append({
            "step": 5,
            "name": "Recommendations",
            "thinking": recommendations
        })
        self._display_step(5, "Recommendations", recommendations)

        elapsed_time = time.time() - start_time

        result = {
            "pattern": "Reasoning (ReAct)",
            "steps": self.reasoning_steps,
            "total_iterations": len(self.reasoning_steps),
            "execution_time_seconds": elapsed_time,
            "final_analysis": {
                "initial": initial_analysis,
                "security": security_analysis,
                "performance": performance_analysis,
                "correctness": correctness_analysis,
                "recommendations": recommendations
            }
        }

        self._display_summary(result)
        return result

    def _think_step(self, context: str, instruction: str) -> str:
        """
        Perform a thinking step using the LLM.

        Args:
            context: The current context (code + previous analysis)
            instruction: What to think about

        Returns:
            The reasoning result
        """
        self.log_step("Thinking", instruction)

        try:
            response = groq_client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[{
                    "role": "user",
                    "content": f"{context}\n\nInstruction: {instruction}\n\nProvide a concise, structured analysis:"
                }],
                max_tokens=MAX_TOKENS,
                temperature=0.3
            )
            return response.choices[0].message.content
        except Exception as e:
            error_msg = f"Error in thinking step: {str(e)}"
            self.logger.error(error_msg)
            return error_msg

    def _display_step(self, step_num: int, title: str, content: str):
        """Display a reasoning step in formatted output."""
        # Truncate long content for display
        display_content = content[:300] + "..." if len(content) > 300 else content

        panel = Panel(
            display_content,
            title=f"[bold]Step {step_num}: {title}[/bold]",
            border_style="cyan",
            expand=False
        )
        console.print(panel)

    def _display_summary(self, result: Dict[str, Any]):
        """Display execution summary."""
        from rich.table import Table

        table = Table(title="ReAct Analysis Summary", show_header=True, header_style="bold cyan")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")

        table.add_row("Total Steps", str(result["total_iterations"]))
        table.add_row("Execution Time", f"{result['execution_time_seconds']:.2f}s")
        table.add_row("Pattern", result["pattern"])

        console.print(table)
