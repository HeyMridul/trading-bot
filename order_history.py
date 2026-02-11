#!/usr/bin/env python3
"""
Order History Viewer - Bonus Utility
View your recent orders on Binance Futures Testnet
"""
import sys
import click
from datetime import datetime
from dotenv import load_dotenv
from tabulate import tabulate

from bot import BinanceFuturesClient, setup_logger


load_dotenv()


def format_timestamp(timestamp):
    """Convert timestamp to readable format."""
    return datetime.fromtimestamp(timestamp / 1000).strftime('%Y-%m-%d %H:%M:%S')


@click.command()
@click.option(
    '--symbol',
    '-s',
    help='Filter by symbol (e.g., BTCUSDT). Shows all symbols if not specified.'
)
@click.option(
    '--limit',
    '-l',
    default=10,
    type=int,
    help='Number of orders to fetch (default: 10, max: 100)'
)
@click.option(
    '--status',
    type=click.Choice(['NEW', 'FILLED', 'CANCELED', 'PARTIALLY_FILLED'], case_sensitive=False),
    help='Filter by order status'
)
def main(symbol, limit, status):
    """
    View recent order history from Binance Futures Testnet.
    
    \b
    Examples:
      # View last 10 orders
      python order_history.py
    
      # View last 20 BTCUSDT orders
      python order_history.py -s BTCUSDT -l 20
    
      # View filled orders only
      python order_history.py --status FILLED
    """
    click.echo(click.style("\n📊 Binance Futures Order History Viewer\n", fg='cyan', bold=True))
    
    try:
        # Initialize client
        logger = setup_logger('order_history')
        client = BinanceFuturesClient()
        
        click.echo("Fetching order history...\n")
        
        # Fetch orders
        if symbol:
            orders = client.client.futures_get_all_orders(
                symbol=symbol.upper(),
                limit=min(limit, 100)
            )
        else:
            # Get account info to find positions
            click.echo("⚠️  Symbol not specified. Fetching orders for all symbols may be slow.\n")
            
            # For simplicity, we'll get orders for common symbols
            common_symbols = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT']
            orders = []
            
            for sym in common_symbols:
                try:
                    sym_orders = client.client.futures_get_all_orders(
                        symbol=sym,
                        limit=limit
                    )
                    orders.extend(sym_orders)
                except:
                    pass
            
            # Sort by time and limit
            orders = sorted(orders, key=lambda x: x['updateTime'], reverse=True)[:limit]
        
        if not orders:
            click.echo(click.style("No orders found.", fg='yellow'))
            return
        
        # Filter by status if specified
        if status:
            orders = [o for o in orders if o['status'] == status.upper()]
        
        if not orders:
            click.echo(click.style(f"No orders found with status: {status}", fg='yellow'))
            return
        
        # Format orders for display
        table_data = []
        
        for order in orders:
            table_data.append([
                order['orderId'],
                order['symbol'],
                order['side'],
                order['type'],
                order['status'],
                order['origQty'],
                order['executedQty'],
                order.get('price', 'Market'),
                order.get('avgPrice', 'N/A'),
                format_timestamp(order['updateTime'])
            ])
        
        # Display table
        headers = [
            'Order ID',
            'Symbol',
            'Side',
            'Type',
            'Status',
            'Qty',
            'Filled',
            'Price',
            'Avg Price',
            'Time'
        ]
        
        click.echo(tabulate(table_data, headers=headers, tablefmt='grid'))
        click.echo(f"\nTotal orders: {len(orders)}")
        
    except ValueError as e:
        click.echo(click.style(f"\n✗ Configuration Error: {e}", fg='red'))
        click.echo("\n💡 Make sure BINANCE_API_KEY and BINANCE_API_SECRET are set")
        sys.exit(1)
        
    except Exception as e:
        click.echo(click.style(f"\n✗ Error: {e}", fg='red'))
        sys.exit(1)


if __name__ == '__main__':
    main()
