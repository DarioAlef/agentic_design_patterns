"""Display Formatter: Factory para criar visuais consistentes no terminal."""

from rich.panel import Panel
from rich.table import Table
from rich.console import Console
from src.utils.constants import PANEL_STYLE_PRIMARY, TRUNCATE_LENGTH


class Formatter:
    """Factory para criar elementos visuais Rich de forma consistente."""

    def __init__(self):
        self.console = Console()

    def panel(self, title: str, content: str, style: str = PANEL_STYLE_PRIMARY,
              expand: bool = False, truncate: bool = False) -> Panel:
        """
        Create a formatted Rich Panel.

        Args:
            title: Título do panel
            content: Conteúdo do panel
            style: Cor/estilo do panel
            expand: Se expande para a largura máxima
            truncate: Se trunca conteúdo muito longo

        Returns:
            Rich Panel object
        """
        if truncate and len(content) > TRUNCATE_LENGTH:
            content = content[:TRUNCATE_LENGTH] + "..."

        return Panel(
            content,
            title=f"[bold]{title}[/bold]",
            border_style=style,
            expand=expand
        )

    def metric_table(self, title: str, metrics: dict, style: str = PANEL_STYLE_PRIMARY) -> Table:
        """
        Create a formatted metrics table.

        Args:
            title: Título da tabela
            metrics: Dict {"Métrica": "Valor"}
            style: Cor do cabeçalho

        Returns:
            Rich Table object
        """
        table = Table(title=title, show_header=True, header_style=f"bold {style}")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")

        for key, value in metrics.items():
            table.add_row(key, str(value))

        return table

    def progress_bar(self, label: str, current: float, total: float = 1.0, width: int = 10) -> str:
        """
        Create ASCII progress bar.

        Args:
            label: Rótulo da barra
            current: Valor atual
            total: Valor máximo
            width: Largura da barra

        Returns:
            String com barra formatada
        """
        percentage = min(current / total, 1.0)
        filled = int(width * percentage)
        empty = width - filled
        bar = "█" * filled + "░" * empty
        return f"{label}: {bar} {percentage:.0%}"

    def display_panel(self, title: str, content: str, style: str = PANEL_STYLE_PRIMARY,
                      expand: bool = False, truncate: bool = False):
        """Display a panel directly to console."""
        self.console.print(self.panel(title, content, style, expand, truncate))

    def display_table(self, title: str, metrics: dict, style: str = PANEL_STYLE_PRIMARY):
        """Display a table directly to console."""
        self.console.print(self.metric_table(title, metrics, style))

    def print(self, content: str, style: str = None):
        """Print content directly with optional style."""
        self.console.print(content, style=style)
