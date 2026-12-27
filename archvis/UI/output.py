# Rice based termnial output for ArchVis. Yay rice (yes im asian)

from rich.console import Console
from rich.rule import Rule
console = Console()


import subprocess

def banner():
    result = subprocess.run(
        ["figlet", "-f", "slant", "ArchVis"],
        capture_output=True,
        text=True
    )
    print(result.stdout)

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
    