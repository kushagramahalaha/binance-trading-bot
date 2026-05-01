import argparse
import sys
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from bot.validators import validate_order_inputs
from bot.orders import place_order
from binance.exceptions import BinanceAPIException, BinanceRequestException

console = Console()

def print_summary_table(validated):
    table = Table(show_header=False, box=None)
    table.add_column("Property", style="cyan", justify="right")
    table.add_column("Value", style="bold white")
    
    table.add_row("Symbol:", validated['symbol'])
    table.add_row("Side:", f"[green]{validated['side']}[/green]" if validated['side'] == 'BUY' else f"[red]{validated['side']}[/red]")
    table.add_row("Type:", validated['type'])
    table.add_row("Quantity:", str(validated['quantity']))
    
    if validated['price']:
        table.add_row("Price:", str(validated['price']))
        
    panel = Panel(table, title="[bold blue]ORDER SUMMARY[/bold blue]", border_style="blue", expand=False)
    console.print(panel)

def print_response_table(response):
    table = Table(show_header=False, box=None)
    table.add_column("Property", style="cyan", justify="right")
    table.add_column("Value", style="bold white")
    
    table.add_row("Order ID:", str(response.get('orderId', 'N/A')))
    
    status = response.get('status', 'UNKNOWN')
    status_color = "green" if status in ["FILLED", "NEW"] else "yellow"
    table.add_row("Status:", f"[{status_color}]{status}[/{status_color}]")
    
    table.add_row("Executed Qty:", str(response.get('executedQty', '0')))
    
    if response.get('avgPrice') and float(response.get('avgPrice')) > 0:
        table.add_row("Avg Price:", str(response.get('avgPrice')))
        
    panel = Panel(table, title="[bold magenta]API RESPONSE[/bold magenta]", border_style="magenta", expand=False)
    console.print(panel)

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument('--symbol', type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument('--side', type=str, required=True, help="Order side: BUY or SELL")
    parser.add_argument('--type', type=str, required=True, help="Order type: MARKET or LIMIT")
    parser.add_argument('--quantity', type=float, required=True, help="Order quantity")
    parser.add_argument('--price', type=float, help="Order price (required for LIMIT orders)")

    args = parser.parse_args()

    try:
        # Validate inputs
        validated = validate_order_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
        
        console.print("\n")
        print_summary_table(validated)

        # Execute order
        with console.status("[bold green]Executing order on Binance Testnet...", spinner="dots"):
            response = place_order(
                symbol=validated['symbol'],
                side=validated['side'],
                order_type=validated['type'],
                quantity=validated['quantity'],
                price=validated['price']
            )
        
        console.print("\n")
        print_response_table(response)
        console.print("\n[bold green]✅ Order executed successfully[/bold green]\n")

    except ValueError as ve:
        console.print(f"\n[bold red]❌ Validation Error:[/bold red] {str(ve)}\n")
        sys.exit(1)
    except BinanceAPIException as bae:
        console.print(f"\n[bold red]❌ Binance API Error:[/bold red] {bae.message}\n")
        sys.exit(1)
    except BinanceRequestException as bre:
        console.print(f"\n[bold red]❌ Network Error:[/bold red] Could not reach Binance API. ({str(bre)})\n")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n[bold red]❌ Unexpected Error:[/bold red] {str(e)}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
