import typer
import questionary
from typing import Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from .client import get_client
from .validators import Side, Type, check_qty, check_price, check_stop_price
from .orders import place_order

app = typer.Typer(add_completion=False)
console = Console()

@app.command()
def trade(
    symbol: Optional[str] = typer.Argument(None),
    side: Optional[Side] = typer.Argument(None),
    type: Optional[Type] = typer.Argument(None),
    qty: Optional[float] = typer.Argument(None),
    price: Optional[float] = typer.Option(None, "--price", "-p"),
    stop_price: Optional[float] = typer.Option(None, "--stop-price", "-s"),
    interactive: bool = typer.Option(False, "--interactive", "-i", help="Run in interactive mode")
):
    if interactive or not symbol:
        console.print(Panel("[bold cyan]Binance Futures Interactive Trading Wizard[/bold cyan]"))
        
        symbol_q = questionary.text("Enter trading symbol (e.g. BTCUSDT):").ask()
        if not symbol_q: return
        symbol = symbol_q.upper()
        
        side_q = questionary.select("Select Order Side:", choices=[s.value for s in Side]).ask()
        if not side_q: return
        side = Side(side_q)
        
        type_q = questionary.select("Select Order Type:", choices=[t.value for t in Type]).ask()
        if not type_q: return
        type = Type(type_q)
        
        qty_q = questionary.text("Enter Quantity (e.g. 0.01):").ask()
        if not qty_q: return
        try:
            qty = float(qty_q)
        except ValueError:
            console.print("[red]Invalid quantity![/red]")
            return
            
        if type in [Type.LIMIT, Type.STOP]:
            price_q = questionary.text(f"Enter Limit Price for {symbol}:").ask()
            if not price_q: return
            try:
                price = float(price_q)
            except ValueError:
                console.print("[red]Invalid price![/red]")
                return
                
        if type == Type.STOP:
            stop_q = questionary.text(f"Enter Stop Trigger Price for {symbol}:").ask()
            if not stop_q: return
            try:
                stop_price = float(stop_q)
            except ValueError:
                console.print("[red]Invalid stop price![/red]")
                return

    try:
        q = check_qty(qty)
        p = check_price(type, price)
        sp = check_stop_price(type, stop_price)
    except ValueError as e:
        console.print(f"[bold red]Validation Error: {e}[/bold red]")
        raise typer.Exit(1)

    table = Table(title="Order Execution Summary")
    table.add_column("Symbol", style="cyan")
    table.add_column("Side", style="green" if side == Side.BUY else "red")
    table.add_column("Type", style="yellow")
    table.add_column("Quantity", style="magenta")
    if p: table.add_column("Price", style="blue")
    if sp: table.add_column("Stop Price", style="red")

    if p and sp: table.add_row(symbol, side.value, type.value, str(q), str(p), str(sp))
    elif p: table.add_row(symbol, side.value, type.value, str(q), str(p))
    else: table.add_row(symbol, side.value, type.value, str(q))
    
    console.print(table)
    
    # Prompt confirmation only if we just guided them interactively
    if interactive or not symbol:
        confirm = questionary.confirm("Execute this order on Testnet?").ask()
        if not confirm:
            console.print("[yellow]Order aborted.[/yellow]")
            raise typer.Exit()

    with console.status("[bold green]Contacting Binance Testnet...[/bold green]"):
        try:
            client = get_client()
            res = place_order(client, symbol, side, type, q, p, sp)
            
            console.print(Panel(
                f"[bold green]✅ Success![/bold green]\n"
                f"Order ID: {res.get('orderId')}\n"
                f"Status: {res.get('status')}\n"
                f"Filled Qty: {res.get('executedQty')}", 
                expand=False
            ))
            
        except Exception as e:
            console.print(f"\n[bold red]Error:[/bold red] {e}")
            raise typer.Exit(1)

if __name__ == "__main__":
    app()
