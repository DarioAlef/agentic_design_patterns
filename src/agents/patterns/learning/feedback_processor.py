"""Feedback Processor: Processa feedback e ajusta comportamento do agente."""

from src.utils.constants import (
    POSITIVE_FEEDBACK_THRESHOLD, EXPLORATION_DECAY, EXPLORATION_INCREASE,
    MIN_EXPLORATION_RATE, MAX_EXPLORATION_RATE
)
from src.utils.logger import Logger


class FeedbackProcessor:
    """Processes user feedback and adjusts exploration rate."""

    def __init__(self):
        self.logger = Logger("FeedbackProcessor")
        self.feedback_history = []

    def request_feedback(self) -> float:
        """
        Request user feedback on analysis quality.

        Returns:
            Score from 0.0 to 1.0
        """
        self.logger.print("\n[bold yellow]Provide feedback on analysis quality[/bold yellow]")
        self.logger.print("Rate from 1-10 (1=poor, 10=excellent): ", end="")

        try:
            score_input = input().strip()
            score = float(score_input) / 10.0
            return max(0.0, min(1.0, score))  # Clamp between 0 and 1
        except ValueError:
            self.logger.warning("Invalid input, assuming neutral feedback (0.5)")
            return 0.5

    def process_feedback(self, feedback_score: float, exploration_rate: float) -> dict:
        """
        Process feedback and return adjustments.

        Args:
            feedback_score: User's score (0-1)
            exploration_rate: Current exploration rate

        Returns:
            Dict with adjustments and feedback info
        """
        # Store feedback
        self.feedback_history.append({"score": feedback_score})

        # Determine adjustment
        if feedback_score > POSITIVE_FEEDBACK_THRESHOLD:
            # Good feedback: reduce exploration (exploit more)
            multiplier = EXPLORATION_DECAY
            message = "Good feedback - reducing exploration"
            self.logger.success(message)
        else:
            # Poor feedback: increase exploration
            multiplier = EXPLORATION_INCREASE
            message = "Negative feedback - increasing exploration"
            self.logger.warning(message)

        # Calculate new exploration rate
        new_rate = exploration_rate * multiplier
        new_rate = max(MIN_EXPLORATION_RATE, min(MAX_EXPLORATION_RATE, new_rate))

        return {
            "new_exploration_rate": new_rate,
            "multiplier": multiplier,
            "message": message,
            "improved": feedback_score > POSITIVE_FEEDBACK_THRESHOLD
        }

    def get_stats(self) -> dict:
        """Get feedback statistics."""
        return {
            "total_feedback": len(self.feedback_history),
            "feedback_history": self.feedback_history
        }
