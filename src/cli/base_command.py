"""Base Command: Classe base para comandos CLI."""

from pathlib import Path
from rich.console import Console


class BaseCommand:
    """Base class for CLI commands."""

    def __init__(self):
        self.console = Console()

    def load_code_file(self, file_path: str) -> str:
        """Load code from a file."""
        try:
            path = Path(file_path)
            if not path.exists():
                self.console.print(f"[red]Error: File not found: {file_path}[/red]")
                raise FileNotFoundError(file_path)
            return path.read_text()
        except Exception as e:
            self.console.print(f"[red]Error reading file: {e}[/red]")
            raise

    def print_header(self, title: str, subtitle: str = ""):
        """Print a command header."""
        from rich.panel import Panel
        self.console.print(Panel(
            f"[bold cyan]{title}[/bold cyan]" + (f"\n{subtitle}" if subtitle else ""),
            border_style="cyan"
        ))

    def print_success(self, message: str):
        """Print a success message."""
        self.console.print(f"\n[bold green]✓ {message}[/bold green]")

    def print_info(self, message: str):
        """Print an info message."""
        self.console.print(f"[cyan]{message}[/cyan]")
