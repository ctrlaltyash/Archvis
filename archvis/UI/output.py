""""Rice based termnial output for ArchVis"""

from rich.console import Console
from rich.rule import Rule

console = Console()


def banner() -> None:
    console.print(Rule(title="ArchVis", style="bold blue"))

def heading(text: str) -> None:
    console.print(f"\n[bold blue]{text}[/bold blue]")

def plain(text: str) -> None:
    console.print(text, markup=False)

def success(text: str) -> None:
    console.print(f"[bold green]{text}[/bold green]")

def error(text: str) -> None:
    console.print(f"[bold red]{text}[/bold red]")

def warning(text: str) -> None:
    console.print(f"[bold yellow]{text}[/bold yellow]")
    