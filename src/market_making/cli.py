import typer
from rich import print
app = typer.Typer(help='Market microstructure research tools.')
@app.command()
def version() -> None:
    print('[bold]market-microstructure-backtest[/bold] 0.1.0')
