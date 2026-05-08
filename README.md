# Binance Futures Testnet Trading Bot

A simplified Python trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

---

# Features

- Place MARKET orders
- Place LIMIT orders
- Supports BUY and SELL
- CLI-based input using argparse
- Input validation
- Logging of API requests and responses
- Error handling for invalid inputs and API failures
- Modular and reusable project structure

---

# Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│
├── .env
├── .gitignore
├── cli.py
├── README.md
└── requirements.txt
```

---

# Requirements

- Python 3.x
- Binance Futures Testnet account
- Binance Futures Testnet API Key & Secret

---

# Installation & Setup

## 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
cd trading_bot
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Binance Futures Testnet Setup

1. Open Binance Futures Testnet:

https://testnet.binancefuture.com/

2. Create/Login to Testnet account

3. Generate API Key and Secret

4. Create `.env` file in project root

Example:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_secret_key
```

---

# Running the Application

## MARKET Order Example

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

## LIMIT Order Example

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

---

# CLI Arguments

| Argument | Description |
|---|---|
| --symbol | Trading pair (e.g., BTCUSDT) |
| --side | BUY or SELL |
| --type | MARKET or LIMIT |
| --quantity | Order quantity |
| --price | Required for LIMIT orders |

---

# Example Output

```text
========== ORDER REQUEST ==========
Symbol      : BTCUSDT
Side        : BUY
Order Type  : MARKET
Quantity    : 0.001
===================================

✅ ORDER PLACED SUCCESSFULLY

========== ORDER RESPONSE ==========
Order ID       : 12345678
Status         : FILLED
Executed Qty   : 0.001
Avg Price      : 104231.50
====================================
```

---

# Logging

Logs are stored in:

```text
logs/trading_bot.log
```

The log file contains:
- API request details
- API responses
- Errors and exceptions

---

# Error Handling

The application handles:
- Invalid input values
- Missing price for LIMIT orders
- Binance API exceptions
- Network/API failures

---

# Assumptions

- Binance Futures Testnet (USDT-M) is used
- User has valid Testnet API credentials
- Hedge mode is disabled
- Internet connection is available

---

# Dependencies

Main libraries used:

- python-binance
- python-dotenv
- argparse
- logging

---

# Security Notes

- API keys are stored in `.env`
- `.env` is excluded using `.gitignore`
- API secrets should never be shared publicly

---

# Future Improvements

- Add Stop-Limit orders
- Add Rich CLI UI
- Add menu-driven interface
- Add lightweight frontend

---

# Author

Yutika Madwai