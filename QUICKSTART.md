# Quick Reference Guide

## Installation (One-Time Setup)

```bash
# Option 1: Using setup script (Linux/Mac)
chmod +x setup.sh
./setup.sh

# Option 2: Manual setup
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API credentials
```

## Verify Setup

```bash
python test_setup.py
```

## Common Commands

### Market Orders

```bash
# Buy BTC with market order
python cli.py -s BTCUSDT -d BUY -t MARKET -q 0.001

# Sell ETH with market order
python cli.py -s ETHUSDT -d SELL -t MARKET -q 0.01
```

### Limit Orders

```bash
# Buy BTC at $45,000
python cli.py -s BTCUSDT -d BUY -t LIMIT -q 0.001 -p 45000

# Sell ETH at $2,500
python cli.py -s ETHUSDT -d SELL -t LIMIT -q 0.01 -p 2500
```

### View Order History (Bonus)

```bash
# View last 10 orders
python order_history.py

# View BTCUSDT orders
python order_history.py -s BTCUSDT -l 20

# View only filled orders
python order_history.py --status FILLED
```

## CLI Options Reference

| Short | Long | Required | Description | Example |
|-------|------|----------|-------------|---------|
| `-s` | `--symbol` | Yes | Trading pair | `BTCUSDT` |
| `-d` | `--side` | Yes | BUY or SELL | `BUY` |
| `-t` | `--type` | Yes | MARKET or LIMIT | `MARKET` |
| `-q` | `--quantity` | Yes | Amount to trade | `0.001` |
| `-p` | `--price` | No* | Limit price (*req. for LIMIT) | `45000` |
| `-v` | `--verbose` | No | Verbose logging | - |

## Environment Variables

Create a `.env` file with:

```bash
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

## File Locations

| File/Directory | Purpose |
|----------------|---------|
| `cli.py` | Main application entry point |
| `bot/` | Core business logic modules |
| `logs/` | Application log files |
| `.env` | Environment variables (create from .env.example) |
| `requirements.txt` | Python dependencies |

## Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| "API credentials not found" | Set env variables in `.env` |
| "Symbol not available" | Check symbol exists on testnet |
| "Insufficient margin" | Get testnet funds from faucet |
| "Connection error" | Check internet connection |
| "Module not found" | Run `pip install -r requirements.txt` |

## Getting Testnet Credentials

1. Go to: https://testnet.binancefuture.com/
2. Login (GitHub/Google/Email)
3. Generate API Key
4. Get testnet USDT (free)

## Common Trading Pairs

- `BTCUSDT` - Bitcoin
- `ETHUSDT` - Ethereum
- `BNBUSDT` - Binance Coin
- `ADAUSDT` - Cardano
- `DOGEUSDT` - Dogecoin
- `SOLUSDT` - Solana

## Log Files

- `logs/market_order.log` - MARKET order activity
- `logs/limit_order.log` - LIMIT order activity

## Exit Codes

- `0` - Success
- `1` - Error occurred

## Help Command

```bash
python cli.py --help
```

## Example Workflow

```bash
# 1. Setup (one time)
./setup.sh

# 2. Activate environment
source venv/bin/activate

# 3. Verify setup
python test_setup.py

# 4. Place your first order
python cli.py -s BTCUSDT -d BUY -t MARKET -q 0.001

# 5. Check order history
python order_history.py

# 6. Review logs
cat logs/market_order.log
```

## Tips

- Start with small quantities
- Use MARKET orders for guaranteed execution
- Use LIMIT orders for price control
- Check logs for detailed information
- Always verify on testnet first

## Support

- Check README.md for detailed documentation
- Check OVERVIEW.md for architecture details
- Review log files for debugging
- Verify environment variables are set

---

**Remember**: This is testnet - no real money is involved! 🎓
