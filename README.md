# Binance Futures Testnet Bot

binance Futures Testnet: A trading bot that is clean and production ready (USDT-M). This project contains state-of-the-art functions such as an Interactive CLI Wizard, a Streamlit Web Dashboard, and Stop-Limit assistance to fulfill the maximum functionality possible!

## Setup
Install all dependencies:
```bash
pip install -r requirements.txt
```
In`.env` and enter Testnet API keys into it.

## Features & Usage

### Interactive CLI Wizard
You can directly start the bot without arguments in order to start with a beautiful, guided menu system. It will cautiously process you through inputs, handle validations, and seek confirmation prior to the trading of trades.
```bash
python -m bot.cli
```

### Standard CLI Mode
Raw mode All commands can be executed immediately:

**Market Order**
```bash
python -m bot.cli BTCUSDT BUY MARKET 0.05
```

**Limit Order**
```bash
python -m bot.cli BTCUSDT BUY LIMIT 0.01 --price 60000
```

**Stop Order**
```bash
python -m bot.cli BTCUSDT BUY STOP 0.01 --price 61000 --stop-price 60500
```

### Web Dashboard UI
Startup to the lightweight, point-and-click dashboard that is securely constructed over the trading architecture with Streamlit.
```bash
python -m streamlit run ui.py
```

## Assumptions
- Requires Python 3.8+
- Purposely bound in the Testnet environment (testnet=True safely hard coded into the client).
- The entire operations, validation, and API feedback successfully stream directly over trading_bot.log.
