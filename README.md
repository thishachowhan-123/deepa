# Binance Futures Testnet Trading Bot

## Overview

A Python CLI-based trading bot that supports placing Market and Limit orders on Binance Futures Testnet.

This project demonstrates:

* Structured Python code
* Input validation
* Logging
* Error handling
* BUY and SELL orders
* MARKET and LIMIT order types

## Project Structure

trading_bot/

├── bot/

│   ├── **init**.py

│   ├── client.py

│   ├── orders.py

│   ├── validators.py

│   └── logging_config.py

├── logs/

├── cli.py

├── requirements.txt

└── README.md

## Installation

```bash
pip install -r requirements.txt
```

## Run Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Run Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

## Features

* Market Orders
* Limit Orders
* BUY / SELL Support
* Input Validation
* Logging
* Exception Handling

## Assumptions

* Binance Futures Testnet API access may not be available.
* Mock client responses are used for testing and demonstration.

## Author

Your Name
thisha chowhan
Note:
This implementation currently uses a mock Binance client for demonstration and testing purposes. Replacing the mock client with the Binance Futures Testnet API client requires only changes in bot/client.py.