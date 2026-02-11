# System Architecture Diagram

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER (CLI)                              │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ Command Input
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      PRESENTATION LAYER                         │
│                          (cli.py)                               │
│                                                                 │
│  • Parse CLI arguments                                          │
│  • Format output                                                │
│  • User interaction                                             │
│  • Display results                                              │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ Validated Input
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      BUSINESS LOGIC LAYER                       │
│                         (orders.py)                             │
│                                                                 │
│  • Orchestrate order placement                                  │
│  • Apply business rules                                         │
│  • Process responses                                            │
│  • Error coordination                                           │
└──────────┬──────────────────────────────────────┬───────────────┘
           │                                      │
           │ Uses                                 │ Uses
           │                                      │
           ▼                                      ▼
┌──────────────────────────┐         ┌──────────────────────────┐
│     DOMAIN LAYER         │         │  INFRASTRUCTURE LAYER    │
│   (validators.py)        │         │      (client.py)         │
│                          │         │                          │
│  • Input validation      │         │  • API communication     │
│  • Business constraints  │         │  • Authentication        │
│  • Type enforcement      │         │  • Network handling      │
│  • Error messages        │         │  • Response parsing      │
└──────────────────────────┘         └────────────┬─────────────┘
                                                  │
                                                  │ HTTPS
                                                  │
                                                  ▼
                                     ┌──────────────────────────┐
                                     │   BINANCE FUTURES API    │
                                     │   (Testnet)              │
                                     │                          │
                                     │  https://testnet.        │
                                     │  binancefuture.com       │
                                     └──────────────────────────┘
```

## Component Interactions

```
User Input Flow:
━━━━━━━━━━━━━━

    User
      │
      │ python cli.py -s BTCUSDT -d BUY -t MARKET -q 0.001
      │
      ▼
   cli.py ─────────────────┐
      │                    │
      │ 1. Parse args      │ logging_config.py
      │                    │ (Setup logger)
      │◄───────────────────┘
      │
      │ 2. Initialize
      ▼
 BinanceFuturesClient
      │
      │ 3. Test connection
      │─────────────► Binance API
      │◄─────────────
      │
      │ 4. Create OrderManager
      ▼
 OrderManager ──────────────┐
      │                     │
      │ 5. Validate input   │ OrderValidator
      │◄────────────────────┘
      │
      │ 6. Verify symbol
      │─────────────► BinanceFuturesClient ─────► Binance API
      │◄─────────────                      ◄─────
      │
      │ 7. Place order
      │─────────────► BinanceFuturesClient ─────► Binance API
      │◄─────────────                      ◄─────
      │
      │ 8. Process response
      │
      ▼
   Result
      │
      │ 9. Format & display
      ▼
    User
```

## Data Flow

```
Input Data Flow:
───────────────

CLI Args → Validators → OrderManager → Client → Binance API


Output Data Flow:
────────────────

Binance API → Client → OrderManager → CLI → User
                 │
                 ├─────► Logs (files)
                 └─────► Console (stdout)
```

## Error Handling Flow

```
Error Propagation:
─────────────────

Binance API Error
       │
       ▼
BinanceFuturesClient
       │
       │ Log error
       │ Wrap exception
       │
       ▼
OrderManager
       │
       │ Catch exception
       │ Structure error
       │ Log details
       │
       ▼
CLI
       │
       │ Format error
       │ Display to user
       │
       ▼
User sees clear error message
```

## Logging Flow

```
Logging Architecture:
────────────────────

All Modules
    │
    ├──► logging_config.py (Configuration)
    │         │
    │         ├──► FileHandler ──► logs/market_order.log
    │         │                     logs/limit_order.log
    │         │
    │         └──► ConsoleHandler ──► Terminal (stdout)
    │
    └──► Logger instances
             │
             ├──► INFO level → Both file & console
             ├──► DEBUG level → File only
             └──► ERROR level → Both file & console
```

## Module Dependencies

```
Dependency Graph:
────────────────

cli.py
  │
  ├──► bot/__init__.py
  │     │
  │     ├──► bot/client.py
  │     │      └──► binance (external)
  │     │
  │     ├──► bot/orders.py
  │     │      ├──► bot/client.py
  │     │      └──► bot/validators.py
  │     │
  │     ├──► bot/validators.py
  │     │      └──► (no dependencies)
  │     │
  │     └──► bot/logging_config.py
  │            └──► logging (stdlib)
  │
  ├──► click (external)
  └──► python-dotenv (external)
```

## File System Layout

```
File System:
───────────

trading_bot/
    │
    ├── Code Layer
    │   ├── cli.py ────────────► Entry Point
    │   └── bot/
    │       ├── __init__.py ───► Package
    │       ├── client.py ─────► Infrastructure
    │       ├── orders.py ─────► Business Logic
    │       ├── validators.py ─► Domain Logic
    │       └── logging_config.py → Cross-cutting
    │
    ├── Configuration Layer
    │   ├── .env ──────────────► Credentials (gitignored)
    │   ├── .env.example ──────► Template
    │   └── requirements.txt ──► Dependencies
    │
    ├── Documentation Layer
    │   ├── README.md ─────────► Main docs
    │   ├── OVERVIEW.md ───────► Architecture
    │   ├── QUICKSTART.md ─────► Quick guide
    │   └── CHECKLIST.md ──────► Verification
    │
    ├── Utilities Layer
    │   ├── setup.sh ──────────► Setup script
    │   ├── test_setup.py ─────► Verification
    │   └── order_history.py ──► Bonus tool
    │
    └── Runtime Layer
        └── logs/
            ├── market_order.log
            └── limit_order.log
```

## Execution Flow (Market Order Example)

```
Step-by-Step Execution:
──────────────────────

[1] User runs command
    $ python cli.py -s BTCUSDT -d BUY -t MARKET -q 0.001

[2] cli.py parses arguments
    ├─ symbol = "BTCUSDT"
    ├─ side = "BUY"
    ├─ type = "MARKET"
    └─ quantity = 0.001

[3] Setup logging
    └─ Logger configured for market_order.log

[4] Initialize BinanceFuturesClient
    ├─ Read API credentials from environment
    ├─ Create Binance client instance
    └─ Set testnet URL

[5] Test connection
    ├─ Call futures_ping()
    └─ Verify connectivity

[6] Create OrderManager
    └─ Inject client dependency

[7] Validate inputs
    ├─ OrderValidator.validate_symbol("BTCUSDT")
    ├─ OrderValidator.validate_side("BUY")
    ├─ OrderValidator.validate_order_type("MARKET")
    ├─ OrderValidator.validate_quantity(0.001)
    └─ OrderValidator.validate_price(None, "MARKET")

[8] Verify symbol exists
    ├─ Get exchange info from API
    └─ Check BTCUSDT is available

[9] Place order
    ├─ Call client.place_market_order()
    ├─ Client calls Binance API
    └─ Receive order response

[10] Process response
     ├─ Extract order details
     ├─ Structure result
     └─ Log all information

[11] Display to user
     ├─ Format output with colors
     ├─ Show order details
     └─ Show success message

[12] Write logs
     └─ All activity logged to market_order.log

[13] Exit
     └─ Return exit code 0 (success)
```

## Technology Stack Layers

```
┌─────────────────────────────────────┐
│         User Interface              │
│            (Click CLI)              │
├─────────────────────────────────────┤
│      Application Layer              │
│    (cli.py + bot/orders.py)         │
├─────────────────────────────────────┤
│       Domain Layer                  │
│     (bot/validators.py)             │
├─────────────────────────────────────┤
│    Infrastructure Layer             │
│      (bot/client.py)                │
├─────────────────────────────────────┤
│      External Services              │
│   (Binance API - python-binance)    │
└─────────────────────────────────────┘

        Cross-Cutting Concerns
        (bot/logging_config.py)
```

---

This architecture follows SOLID principles and clean architecture patterns, making the system maintainable, testable, and extensible.
