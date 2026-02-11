# Binance Futures Trading Bot (TESTNET)

A production-ready Python CLI application for placing MARKET and LIMIT orders on Binance Futures Testnet. Built with clean architecture, comprehensive validation, and detailed logging.

## 🎯 Features

- ✅ **Order Types**: MARKET and LIMIT orders
- ✅ **Order Sides**: BUY and SELL
- ✅ **Clean CLI**: User-friendly interface with `click`
- ✅ **Robust Validation**: Comprehensive input validation with clear error messages
- ✅ **Detailed Logging**: Structured logging to files with both console and file output
- ✅ **Error Handling**: Graceful handling of API errors, network issues, and validation failures
- ✅ **Testnet Only**: Safe testing environment with no real funds at risk
- ✅ **Clean Architecture**: Separation of concerns with modular design

## 📁 Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py          # Package initialization
│   ├── client.py            # Binance API client wrapper
│   ├── orders.py            # Order placement logic
│   ├── validators.py        # Input validation utilities
│   └── logging_config.py    # Logging configuration
├── cli.py                   # CLI entry point
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── .env.example            # Environment variables template
└── logs/                   # Log files directory
    ├── market_order.log    # Market order logs
    └── limit_order.log     # Limit order logs
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Binance Futures Testnet API credentials

### Installation

1. **Clone or download the project**:
   ```bash
   cd trading_bot
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   
   # On Linux/Mac
   source venv/bin/activate
   
   # On Windows
   venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   
   Create a `.env` file in the project root:
   ```bash
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_API_SECRET=your_testnet_api_secret_here
   ```
   
   Alternatively, export them directly:
   ```bash
   # Linux/Mac
   export BINANCE_API_KEY="your_testnet_api_key_here"
   export BINANCE_API_SECRET="your_testnet_api_secret_here"
   
   # Windows (Command Prompt)
   set BINANCE_API_KEY=your_testnet_api_key_here
   set BINANCE_API_SECRET=your_testnet_api_secret_here
   
   # Windows (PowerShell)
   $env:BINANCE_API_KEY="your_testnet_api_key_here"
   $env:BINANCE_API_SECRET="your_testnet_api_secret_here"
   ```

## 🔑 Getting Binance Testnet API Keys

1. **Visit Binance Futures Testnet**:
   - Go to: https://testnet.binancefuture.com/

2. **Login/Register**:
   - Click "Login" or "Register" at the top right
   - You can login with your GitHub, Google, or email account
   - No KYC required for testnet

3. **Generate API Keys**:
   - After logging in, go to your account settings
   - Navigate to API Management
   - Click "Create API" or "Generate HMAC_SHA256 Key"
   - Save your API Key and Secret Key (you won't be able to see the secret again)

4. **Get Testnet USDT**:
   - The testnet provides free test USDT
   - Look for a "Get Test Funds" or similar button
   - You'll receive testnet USDT to practice trading

## 📖 Usage

### Basic Command Structure

```bash
python cli.py --symbol SYMBOL --side SIDE --type TYPE --quantity QTY [--price PRICE]
```

### Options

| Option | Short | Required | Description | Example |
|--------|-------|----------|-------------|---------|
| `--symbol` | `-s` | Yes | Trading pair symbol | `BTCUSDT` |
| `--side` | `-d` | Yes | Order side (BUY/SELL) | `BUY` |
| `--type` | `-t` | Yes | Order type (MARKET/LIMIT) | `MARKET` |
| `--quantity` | `-q` | Yes | Order quantity | `0.001` |
| `--price` | `-p` | No* | Limit price (*required for LIMIT) | `45000` |
| `--verbose` | `-v` | No | Enable verbose logging | - |

### Examples

#### 1. Place a MARKET BUY order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

#### 2. Place a MARKET SELL order (short form)
```bash
python cli.py -s ETHUSDT -d SELL -t MARKET -q 0.01
```

#### 3. Place a LIMIT BUY order
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 45000
```

#### 4. Place a LIMIT SELL order
```bash
python cli.py -s ETHUSDT -d SELL -t LIMIT -q 0.01 -p 2000
```

#### 5. With verbose logging
```bash
python cli.py -s BTCUSDT -d BUY -t MARKET -q 0.001 -v
```

### Interactive Help

```bash
python cli.py --help
```

## 📊 Example Output

### Successful MARKET Order

```
╔═══════════════════════════════════════════════════╗
║   Binance Futures Trading Bot (TESTNET)          ║
║   Safe environment for testing trading strategies ║
╚═══════════════════════════════════════════════════╝

ℹ Initializing Binance Futures client...
ℹ Testing connection to Binance Futures Testnet...
✓ Connected to Binance Futures Testnet

============================================================
ORDER SUMMARY
============================================================
Symbol:        BTCUSDT
Side:          BUY
Type:          MARKET
Quantity:      0.001
============================================================

Do you want to proceed with this order? [Y/n]: y

ℹ Placing order...

============================================================
ORDER EXECUTED SUCCESSFULLY
============================================================

📋 Order Details:
   Order ID:       12345678
   Symbol:         BTCUSDT
   Side:           BUY
   Type:           MARKET
   Quantity:       0.001

📊 Execution:
   Status:         FILLED
   Executed Qty:   0.001
   Average Price:  45234.50

✓ Order completed!

📝 Detailed logs saved to: logs/market_order.log
```

### Validation Error Example

```
✗ Validation Error: Price is required for LIMIT orders
```

## 📝 Logging

The bot maintains detailed logs for troubleshooting and audit purposes:

- **Location**: `logs/` directory
- **Files**: 
  - `market_order.log` - All MARKET order activities
  - `limit_order.log` - All LIMIT order activities

### Log Format

```
2024-02-07 10:30:45 - trading_bot - INFO - Starting order execution
2024-02-07 10:30:45 - bot.validators - INFO - ✓ All parameters validated successfully
2024-02-07 10:30:45 - bot.orders - INFO - Order Request Summary:
2024-02-07 10:30:45 - bot.orders - INFO -   Symbol:     BTCUSDT
2024-02-07 10:30:45 - bot.orders - INFO -   Side:       BUY
2024-02-07 10:30:45 - bot.orders - INFO -   Type:       MARKET
2024-02-07 10:30:45 - bot.orders - INFO -   Quantity:   0.001
```

## 🛡️ Error Handling

The bot handles various error scenarios gracefully:

### 1. Validation Errors
- Invalid symbol format
- Missing required parameters
- Invalid numeric values
- Wrong enum values

### 2. API Errors
- Invalid API credentials
- Insufficient margin
- Invalid symbol
- Rate limiting
- Invalid order parameters

### 3. Network Errors
- Connection timeouts
- Network unavailability
- DNS resolution failures

### 4. Runtime Errors
- Unexpected exceptions
- All errors are logged and displayed clearly

## 🏗️ Architecture

### Clean Separation of Concerns

1. **`client.py`**: Binance API wrapper
   - Handles all API communication
   - Manages authentication
   - Provides clean interface for order placement

2. **`validators.py`**: Input validation
   - Validates all user inputs
   - Provides clear error messages
   - Ensures data integrity

3. **`orders.py`**: Order management
   - Orchestrates order placement
   - Processes API responses
   - Structures result data

4. **`logging_config.py`**: Logging setup
   - Configures file and console logging
   - Manages log file paths
   - Provides structured logging

5. **`cli.py`**: User interface
   - CLI argument parsing
   - User interaction
   - Output formatting

## 🔒 Security Best Practices

- ✅ API keys stored in environment variables (never hardcoded)
- ✅ Testnet-only operation (no real funds at risk)
- ✅ Input validation to prevent injection attacks
- ✅ Secure credential handling

## 🐛 Troubleshooting

### Issue: "API credentials not found"
**Solution**: Ensure environment variables are set correctly
```bash
# Verify variables are set
echo $BINANCE_API_KEY
echo $BINANCE_API_SECRET
```

### Issue: "Symbol XXXUSDT is not available"
**Solution**: Check that the symbol exists on Binance Futures Testnet
- Common symbols: BTCUSDT, ETHUSDT, BNBUSDT, ADAUSDT

### Issue: "Insufficient margin"
**Solution**: Get more testnet USDT from the testnet faucet
- Visit https://testnet.binancefuture.com/
- Look for "Get Test Funds" option

### Issue: Connection errors
**Solution**: 
- Check your internet connection
- Verify firewall settings
- Ensure Binance Testnet is accessible

## 📚 Dependencies

- `python-binance==1.0.19` - Binance API client
- `click==8.1.7` - CLI framework
- `python-dotenv==1.0.0` - Environment variable management
- `requests==2.31.0` - HTTP library (used by python-binance)

## 🧪 Testing

To test the bot without placing real orders:

1. Use very small quantities (e.g., 0.001 BTC)
2. Start with MARKET orders to ensure connectivity
3. Then try LIMIT orders at prices away from market
4. Review logs to verify behavior

## 🎓 Learning Resources

- [Binance Futures API Documentation](https://binance-docs.github.io/apidocs/futures/en/)
- [Binance Futures Testnet](https://testnet.binancefuture.com/)
- [Python Binance Library](https://python-binance.readthedocs.io/)

## 📋 Assumptions

1. Users have basic knowledge of futures trading concepts
2. Python 3.8+ is installed on the system
3. Users can obtain Binance Testnet API credentials
4. Network connectivity to Binance Testnet is available
5. Users understand the difference between MARKET and LIMIT orders

## 🚀 Future Enhancements

Potential improvements for future versions:

- ✨ Stop-Loss and Take-Profit orders
- ✨ Order modification and cancellation
- ✨ Position management
- ✨ Multi-order batch processing
- ✨ Portfolio tracking
- ✨ Backtesting capabilities
- ✨ Web-based UI

## 📄 License

This project is for educational purposes. Use at your own risk.

## 🤝 Contributing

This is an educational project. Feel free to fork and modify for your own learning.

## ⚠️ Disclaimer

This bot is designed for educational purposes and testnet use only. It should not be used with real funds without proper testing and risk management. Trading cryptocurrencies carries significant risk.

---

**Happy Trading! 🚀**

For issues or questions, please review the logs in the `logs/` directory.
