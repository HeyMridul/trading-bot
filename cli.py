#!/usr/bin/env python3
"""
Binance Futures Trading Bot - CLI Interface
"""
import sys
import click
from pathlib import Path
from dotenv import load_dotenv

from bot import (
    BinanceFuturesClient,
    OrderManager,
    ValidationError,
    setup_logger,
    get_log_file_path
)


# Load environment variables from .env file if it exists
load_dotenv()


def print_banner():
    """Print application banner."""
    banner = """
    ╔═══════════════════════════════════════════════════╗
    ║   Binance Futures Trading Bot (TESTNET)          ║
    ║   Safe environment for testing trading strategies ║
    ╚═══════════════════════════════════════════════════╝
    """
    click.echo(click.style(banner, fg='cyan', bold=True))


def print_success(message: str):
    """Print success message."""
    click.echo(click.style(f"\n✓ {message}", fg='green', bold=True))


def print_error(message: str):
    """Print error message."""
    click.echo(click.style(f"\n✗ {message}", fg='red', bold=True))


def print_info(message: str):
    """Print info message."""
    click.echo(click.style(f"ℹ {message}", fg='blue'))


def print_order_result(result: dict):
    """
    Print formatted order result.
    
    Args:
        result: Order execution result dictionary
    """
    if result['success']:
        click.echo("\n" + "=" * 60)
        click.echo(click.style("ORDER EXECUTED SUCCESSFULLY", fg='green', bold=True))
        click.echo("=" * 60)
        
        click.echo(f"\n📋 Order Details:")
        click.echo(f"   Order ID:       {result['order_id']}")
        click.echo(f"   Symbol:         {result['symbol']}")
        click.echo(f"   Side:           {result['side']}")
        click.echo(f"   Type:           {result['order_type']}")
        click.echo(f"   Quantity:       {result['quantity']}")
        
        if result.get('price'):
            click.echo(f"   Limit Price:    {result['price']}")
        
        click.echo(f"\n📊 Execution:")
        click.echo(f"   Status:         {result['status']}")
        click.echo(f"   Executed Qty:   {result['executed_qty']}")
        click.echo(f"   Average Price:  {result['avg_price']}")
        
        print_success("Order completed!")
        
    else:
        click.echo("\n" + "=" * 60)
        click.echo(click.style("ORDER FAILED", fg='red', bold=True))
        click.echo("=" * 60)
        
        click.echo(f"\n❌ Error: {result.get('error', 'Unknown error')}")
        
        if result.get('error_code'):
            click.echo(f"   Error Code: {result['error_code']}")
        
        click.echo(f"\n📋 Request Details:")
        req = result.get('request', {})
        click.echo(f"   Symbol:    {req.get('symbol', 'N/A')}")
        click.echo(f"   Side:      {req.get('side', 'N/A')}")
        click.echo(f"   Type:      {req.get('order_type', 'N/A')}")
        click.echo(f"   Quantity:  {req.get('quantity', 'N/A')}")
        
        if req.get('price'):
            click.echo(f"   Price:     {req['price']}")


@click.command()
@click.option(
    '--symbol',
    '-s',
    required=True,
    help='Trading pair symbol (e.g., BTCUSDT)'
)
@click.option(
    '--side',
    '-d',
    required=True,
    type=click.Choice(['BUY', 'SELL', 'buy', 'sell'], case_sensitive=False),
    help='Order side: BUY or SELL'
)
@click.option(
    '--type',
    '-t',
    'order_type',
    required=True,
    type=click.Choice(['MARKET', 'LIMIT', 'market', 'limit'], case_sensitive=False),
    help='Order type: MARKET or LIMIT'
)
@click.option(
    '--quantity',
    '-q',
    required=True,
    type=float,
    help='Order quantity (e.g., 0.001 for BTC)'
)
@click.option(
    '--price',
    '-p',
    type=float,
    default=None,
    help='Limit price (required for LIMIT orders)'
)
@click.option(
    '--verbose',
    '-v',
    is_flag=True,
    help='Enable verbose logging'
)
def main(symbol: str, side: str, order_type: str, quantity: float, price: float, verbose: bool):
    """
    Binance Futures Trading Bot - Place MARKET or LIMIT orders on testnet.
    
    \b
    Examples:
      # Place a market buy order
      python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
    
      # Place a limit sell order
      python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 2000
    
      # Short form
      python cli.py -s BTCUSDT -d BUY -t MARKET -q 0.001
    """
    print_banner()
    
    # Normalize inputs
    side = side.upper()
    order_type = order_type.upper()
    
    # Setup logging
    log_file = get_log_file_path(order_type)
    logger = setup_logger('trading_bot', log_file=log_file)
    
    if verbose:
        logger.setLevel('DEBUG')
    
    try:
        # Initialize client
        print_info("Initializing Binance Futures client...")
        client = BinanceFuturesClient()
        
        # Test connection
        print_info("Testing connection to Binance Futures Testnet...")
        client.test_connection()
        print_success("Connected to Binance Futures Testnet")
        
        # Initialize order manager
        order_manager = OrderManager(client)
        
        # Display order summary
        click.echo("\n" + "=" * 60)
        click.echo(click.style("ORDER SUMMARY", fg='yellow', bold=True))
        click.echo("=" * 60)
        click.echo(f"Symbol:        {symbol}")
        click.echo(f"Side:          {side}")
        click.echo(f"Type:          {order_type}")
        click.echo(f"Quantity:      {quantity}")
        if price:
            click.echo(f"Price:         {price}")
        click.echo("=" * 60)
        
        # Confirm before placing order
        if not click.confirm('\nDo you want to proceed with this order?', default=True):
            print_info("Order cancelled by user")
            sys.exit(0)
        
        # Execute order
        print_info("Placing order...")
        result = order_manager.execute_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        
        # Display result
        print_order_result(result)
        
        # Log file location
        click.echo(f"\n📝 Detailed logs saved to: {log_file}")
        
        # Exit with appropriate code
        sys.exit(0 if result['success'] else 1)
        
    except ValidationError as e:
        print_error(f"Validation Error: {e}")
        logger.error(f"Validation error: {e}")
        sys.exit(1)
        
    except ValueError as e:
        print_error(f"Configuration Error: {e}")
        logger.error(f"Configuration error: {e}")
        click.echo("\n💡 Tip: Make sure you have set the following environment variables:")
        click.echo("   - BINANCE_API_KEY")
        click.echo("   - BINANCE_API_SECRET")
        click.echo("\nOr create a .env file in the project root with these values.")
        sys.exit(1)
        
    except KeyboardInterrupt:
        print_info("\nOperation cancelled by user")
        sys.exit(0)
        
    except Exception as e:
        print_error(f"Unexpected Error: {e}")
        logger.exception("Unexpected error occurred")
        sys.exit(1)


if __name__ == '__main__':
    main()
