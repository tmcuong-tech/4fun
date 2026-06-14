from rich import print

print("[red]ERROR[/red]")
print("[green]SUCCESS[/green]")
print("[yellow]WARNING[/yellow]")


from rich.console import Console

console = Console()
console.print("Connected", style="bold green")
console.print("Failed", style="bold red")

from rich import print

print("[bold green][+][/bold green] Connected")
print("[bold red][-][/bold red] Connection failed")
print("[bold yellow][!][/bold yellow] Warning")

from rich.console import Console

console = Console()

console.print("[green][+][/green] Scanning target...")
console.print("[red][-][/red] Port closed")