#!/bin/bash

# Binance Futures Trading Bot - Setup Script
# This script helps you set up the trading bot quickly

echo "╔═══════════════════════════════════════════════════╗"
echo "║   Binance Futures Trading Bot - Setup            ║"
echo "╚═══════════════════════════════════════════════════╝"
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | grep -oP '\d+\.\d+')
required_version="3.8"

if (( $(echo "$python_version < $required_version" | bc -l) )); then
    echo "❌ Error: Python 3.8 or higher is required"
    echo "   Current version: $python_version"
    exit 1
fi

echo "✓ Python version: $python_version"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "⚠ Virtual environment already exists. Skipping..."
else
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "✓ .env file created"
    echo ""
    echo "⚠ IMPORTANT: Please edit .env file and add your Binance API credentials"
    echo "   1. Visit: https://testnet.binancefuture.com/"
    echo "   2. Login and generate API keys"
    echo "   3. Edit .env file with your credentials"
else
    echo "✓ .env file already exists"
fi
echo ""

# Create logs directory
mkdir -p logs
echo "✓ Logs directory created"
echo ""

echo "╔═══════════════════════════════════════════════════╗"
echo "║   Setup Complete!                                 ║"
echo "╚═══════════════════════════════════════════════════╝"
echo ""
echo "Next steps:"
echo "  1. Edit .env file with your API credentials"
echo "  2. Run: source venv/bin/activate (if not already activated)"
echo "  3. Run: python cli.py --help"
echo ""
echo "Example command:"
echo "  python cli.py -s BTCUSDT -d BUY -t MARKET -q 0.001"
echo ""
