# Binance Futures Testnet Trading Bot

## Project Overview

This project is a Python command-line trading bot developed for the
**Binance Futures Testnet**. It demonstrates secure REST API
integration, HMAC SHA256 request signing, command-line interaction,
validation, logging, and automated testing.

The application allows users to place **MARKET** and **LIMIT** orders on
the Binance Futures Testnet while following secure software engineering
practices.

------------------------------------------------------------------------

# Features

-   Binance Futures Testnet integration
-   MARKET and LIMIT order support
-   BUY and SELL orders
-   Secure HMAC SHA256 authentication
-   Environment variable based API key management
-   Command Line Interface (CLI)
-   Input validation
-   Request and response logging
-   Unit tests using pytest

------------------------------------------------------------------------

# Project Architecture

``` text
CLI (main.py)
      │
      ▼
Order Validation
      │
      ▼
Order Service
      │
      ▼
Binance REST Client
      │
      ▼
Binance Futures Testnet API
```

------------------------------------------------------------------------

# Project Structure

``` text
binance-futures-trading-bot-v2/
├── bot/
├── tests/
├── logs/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

------------------------------------------------------------------------

# Installation

``` bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

------------------------------------------------------------------------

# Configuration

Create a `.env` file:

``` env
BINANCE_API_KEY=YOUR_BINANCE_API_KEY
BINANCE_SECRET_KEY=YOUR_BINANCE_SECRET_KEY
BINANCE_BASE_URL=https://testnet.binancefuture.com
```

The repository includes `.env.example` for reference. Never commit your
real `.env` file.

------------------------------------------------------------------------

# Usage

### MARKET Order

``` bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

``` bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 150000
```

------------------------------------------------------------------------

# Running Tests

``` bash
python -m pytest
```

Example result:

``` text
5 passed
```

------------------------------------------------------------------------

# Logging

Every order request and Binance API response is recorded in:

``` text
logs/trading_bot.log
```

The log file is included as part of the submission to demonstrate
successful MARKET and LIMIT order placement.

------------------------------------------------------------------------

# Technologies Used

-   Python 3.12
-   Requests
-   python-dotenv
-   pytest
-   argparse
-   logging

------------------------------------------------------------------------

# Security

-   API keys are stored locally in `.env`.
-   `.env` is excluded through `.gitignore`.
-   `.env.example` is provided for configuration guidance.
-   No sensitive credentials are committed to the repository.

------------------------------------------------------------------------

# Assumptions and Limitations

-   Designed for the Binance Futures Testnet.
-   Supports MARKET and LIMIT orders.
-   Internet access is required to communicate with Binance.
-   Valid Testnet API credentials are required.

------------------------------------------------------------------------

# Future Improvements

-   Order cancellation
-   Position management
-   Take Profit / Stop Loss support
-   Retry mechanism for transient network failures
-   Asynchronous API requests
-   Docker support
-   CI/CD integration with GitHub Actions

------------------------------------------------------------------------

# Author

**Taranpreet Singh**
