"""Logging utilities for agentic design patterns."""

from datetime import datetime
from typing import Optional
from rich.console import Console
from rich.style import Style

console = Console()


class Logger:
    """Structured logger with rich formatting."""

    def __init__(self, name: str = "Agent"):
        self.name = name
        self.logs = []

    def log(self, message: str, style: Optional[Style] = None):
        """Log a message with timestamp."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] [{self.name}] {message}"
        self.logs.append(log_entry)

        if style:
            console.print(log_entry, style=style)
        else:
            console.print(log_entry)

    def info(self, message: str):
        """Log info message."""
        self.log(f"ℹ️  {message}", style="cyan")

    def success(self, message: str):
        """Log success message."""
        self.log(f"✓ {message}", style="green")

    def warning(self, message: str):
        """Log warning message."""
        self.log(f"⚠️  {message}", style="yellow")

    def error(self, message: str):
        """Log error message."""
        self.log(f"✗ {message}", style="red bold")

    def thinking(self, message: str):
        """Log thinking step."""
        self.log(f"💭 {message}", style="blue")

    def action(self, message: str):
        """Log action step."""
        self.log(f"🔧 {message}", style="magenta")

    def observation(self, message: str):
        """Log observation step."""
        self.log(f"👁️  {message}", style="cyan")

    def get_logs(self):
        """Get all logged messages."""
        return self.logs

    def clear(self):
        """Clear all logs."""
        self.logs = []
