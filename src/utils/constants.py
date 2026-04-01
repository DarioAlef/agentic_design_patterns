"""Shared constants used across the project."""

# LLM Configuration
DEFAULT_MAX_TOKENS = 500
DEFAULT_TEMPERATURE = 0.3
REASONING_MAX_TOKENS = 300
ANALYSIS_MAX_TOKENS = 500
JUDGE_MAX_TOKENS = 300

# Reasoning Agent Constants
REASONING_ITERATIONS = 5


# Learning Agent Constants
INITIAL_EXPLORATION_RATE = 0.6
MIN_EXPLORATION_RATE = 0.1
MAX_EXPLORATION_RATE = 0.9
EXPLORATION_DECAY = 0.95
EXPLORATION_INCREASE = 1.05
POSITIVE_FEEDBACK_THRESHOLD = 0.7

# Evaluation Agent Constants
JUDGE_CRITERIA = ["completeness", "accuracy", "clarity", "actionability"]

# Display Constants
PANEL_STYLE_PRIMARY = "cyan"
PANEL_STYLE_SUCCESS = "green"
PANEL_STYLE_WARNING = "yellow"
PANEL_STYLE_ERROR = "red bold"

# Max display length (set high to show full reasoning)
TRUNCATE_LENGTH = 10000
