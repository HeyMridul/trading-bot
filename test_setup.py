#!/usr/bin/env python3
"""
Test script to verify Binance Futures Trading Bot setup.
This script checks:
- Environment variables
- API connectivity
- Symbol availability
"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def print_header(text):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)


def print_success(text):
    """Print success message."""
    print(f"✓ {text}")


def print_error(text):
    """Print error message."""
    print(f"✗ {text}")


def print_info(text):
    """Print info message."""
    print(f"ℹ {text}")


def check_environment_variables():
    """Check if required environment variables are set."""
    print_header("Checking Environment Variables")
    
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    if api_key and api_secret:
        print_success("BINANCE_API_KEY is set")
        print_success("BINANCE_API_SECRET is set")
        print_info(f"API Key (first 10 chars): {api_key[:10]}...")
        return True
    else:
        if not api_key:
            print_error("BINANCE_API_KEY is not set")
        if not api_secret:
            print_error("BINANCE_API_SECRET is not set")
        
        print("\n💡 Please set your environment variables:")
        print("   Option 1: Create a .env file with:")
        print("     BINANCE_API_KEY=your_key")
        print("     BINANCE_API_SECRET=your_secret")
        print("\n   Option 2: Export variables:")
        print("     export BINANCE_API_KEY='your_key'")
        print("     export BINANCE_API_SECRET='your_secret'")
        return False


def check_dependencies():
    """Check if required packages are installed."""
    print_header("Checking Dependencies")
    
    required_packages = [
        'binance',
        'click',
        'dotenv',
        'requests'
    ]
    
    all_installed = True
    
    for package in required_packages:
        try:
            __import__(package if package != 'dotenv' else 'dotenv')
            print_success(f"{package} is installed")
        except ImportError:
            print_error(f"{package} is NOT installed")
            all_installed = False
    
    if not all_installed:
        print("\n💡 Install missing packages:")
        print("   pip install -r requirements.txt")
    
    return all_installed


def check_api_connection():
    """Test connection to Binance Futures API."""
    print_header("Testing API Connection")
    
    try:
        from bot.client import BinanceFuturesClient
        
        print_info("Initializing client...")
        client = BinanceFuturesClient()
        
        print_info("Testing connection...")
        client.test_connection()
        
        print_success("Successfully connected to Binance Futures Testnet!")
        
        # Get account info
        print_info("Fetching account information...")
        account = client.get_account_info()
        
        print_success("Account information retrieved")
        print(f"\n   Account Status:")
        print(f"     Can Trade: {account.get('canTrade', 'N/A')}")
        print(f"     Total Initial Margin: {account.get('totalInitialMargin', 'N/A')} USDT")
        print(f"     Total Maint Margin: {account.get('totalMaintMargin', 'N/A')} USDT")
        
        return True
        
    except ValueError as e:
        print_error(f"Configuration error: {e}")
        return False
    except Exception as e:
        print_error(f"Connection failed: {e}")
        return False


def check_symbol_availability():
    """Check if common symbols are available."""
    print_header("Checking Symbol Availability")
    
    try:
        from bot.client import BinanceFuturesClient
        
        client = BinanceFuturesClient()
        
        common_symbols = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'ADAUSDT']
        
        for symbol in common_symbols:
            info = client.get_symbol_info(symbol)
            if info:
                print_success(f"{symbol} is available")
            else:
                print_error(f"{symbol} is NOT available")
        
        return True
        
    except Exception as e:
        print_error(f"Error checking symbols: {e}")
        return False


def check_directories():
    """Check if required directories exist."""
    print_header("Checking Directory Structure")
    
    required_dirs = [
        'bot',
        'logs'
    ]
    
    all_exist = True
    
    for dir_name in required_dirs:
        dir_path = Path(dir_name)
        if dir_path.exists() and dir_path.is_dir():
            print_success(f"{dir_name}/ directory exists")
        else:
            print_error(f"{dir_name}/ directory is missing")
            all_exist = False
    
    return all_exist


def main():
    """Run all checks."""
    print("\n" + "╔" + "═" * 58 + "╗")
    print("║" + " " * 10 + "Binance Futures Trading Bot" + " " * 20 + "║")
    print("║" + " " * 16 + "Setup Verification" + " " * 24 + "║")
    print("╚" + "═" * 58 + "╝")
    
    results = {}
    
    # Run all checks
    results['directories'] = check_directories()
    results['dependencies'] = check_dependencies()
    results['env_vars'] = check_environment_variables()
    
    if results['env_vars']:
        results['connection'] = check_api_connection()
        if results['connection']:
            results['symbols'] = check_symbol_availability()
    else:
        results['connection'] = False
        results['symbols'] = False
    
    # Print summary
    print_header("Summary")
    
    all_passed = all(results.values())
    
    if all_passed:
        print_success("All checks passed! ✨")
        print("\n🚀 Your bot is ready to use!")
        print("\nExample commands:")
        print("  python cli.py -s BTCUSDT -d BUY -t MARKET -q 0.001")
        print("  python cli.py -s ETHUSDT -d SELL -t LIMIT -q 0.01 -p 2000")
        print("\nFor help:")
        print("  python cli.py --help")
        return 0
    else:
        print_error("Some checks failed")
        print("\n❌ Failed checks:")
        for check, passed in results.items():
            if not passed:
                print(f"   - {check}")
        
        print("\n💡 Please fix the issues above and run this script again")
        return 1


if __name__ == '__main__':
    sys.exit(main())
