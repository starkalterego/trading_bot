# Binance Futures Testnet Trading Bot

> A lightweight, robust Python CLI for executing MARKET and LIMIT orders on the Binance USDT-M Futures Testnet.

This project is built with a focus on **execution quality, modularity, and operational readiness**. It serves as a simplified order executor, explicitly keeping trading strategy out of scope to demonstrate core backend engineering principles: strict input validation, clear separation of concerns, structured logging, and defensive error handling.

---

## 🚀 Features

- **Order Execution:** Place `MARKET` and `LIMIT` orders for both `BUY` and `SELL` sides.
- **Robust CLI:** Built with [Click](https://click.palletsprojects.com/) for a clean, colorful, and intuitive command-line interface.
- **Fail-Fast Validation:** Validates all user inputs (symbols, types, sides, quantities, and conditional pricing) before any network requests are made.
- **Structured Logging:** Implements rotating file logs (`logs/trading.log`) capturing detailed requests, responses, and API errors.
- **Graceful Error Handling:** Custom exception hierarchy ensures API rejections, network timeouts, and invalid inputs are caught and presented cleanly without stack traces.

---

## 🏗 Architecture

The codebase strictly separates responsibilities to ensure maintainability:

```text
trading_bot/
├── bot/
│   ├── client.py          # Binance API interaction & error translation
│   ├── orders.py          # Order orchestration & response normalization
│   ├── validators.py      # Input validation logic
│   ├── exceptions.py      # Custom exception hierarchy
│   └── logging_config.py  # Rotating file logger setup
├── cli.py                 # Click CLI entrypoint & presentation layer
└── requirements.txt       # Pinned dependencies
```

---

## ⚙️ Setup & Installation

### 1. Requirements
- Python 3.10+
- A [Binance Futures Testnet](https://testnet.binancefuture.com) account

### 2. Installation
Clone the repository and set up a virtual environment:

```bash
git clone <your-repo-url>
cd trading_bot

python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### 3. Configuration
Copy the environment template and add your testnet API keys:

```bash
cp .env.example .env
```

Open `.env` and configure your credentials:
```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_SECRET_KEY=your_testnet_secret_key_here
BINANCE_BASE_URL=https://testnet.binancefuture.com
```

---

## 💻 Usage

The bot provides a single command-line interface for placing orders.

### Place a MARKET Order
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

### Place a LIMIT Order
```bash
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 70000
```

### Expected Output
A successful order execution provides a clean, formatted summary:

```text
─── Order Request ───────────────────────
  Symbol     : BTCUSDT
  Side       : SELL
  Type       : LIMIT
  Quantity   : 0.001
  Price      : 70000.0
─────────────────────────────────────────

─── Order Result ────────────────────────
  Order ID   : 1234567890
  Symbol     : BTCUSDT
  Side       : SELL
  Type       : LIMIT
  Status     : NEW
  Filled Qty : 0
  Avg Price  : 0
─────────────────────────────────────────

✓ Order placed successfully.
```

---

## 🛡 Validation & Error Handling

### Validation Rules
Orders will fail locally before hitting the API if they violate these rules:
- **Symbol:** Must be a non-empty string.
- **Side:** Must be exactly `BUY` or `SELL`.
- **Order Type:** Must be exactly `MARKET` or `LIMIT`.
- **Quantity:** Must be a positive numeric value.
- **Price:** Required and must be positive *only* for `LIMIT` orders.

### Error Output
If validation fails or Binance rejects the order, the bot exits cleanly:

```text
✗ Validation failed for 'symbol': Symbol must not be empty.
```
*Note: Detailed tracebacks are suppressed in the console but are fully captured in `logs/trading.log` for debugging.*

---

## 📋 Future Improvements

If the project is extended, the following features are recommended:
- Support for `STOP_MARKET` and `STOP_LIMIT` orders.
- Interactive CLI prompt flow (e.g., using `Inquirer` or `Rich`).
- Order cancellation functionality.
- Market data retrieval commands.
- Automated testing suite (`pytest`).

---
*Disclaimer: This application is intended for controlled testnet execution only. It is not designed for real-funds execution.*
