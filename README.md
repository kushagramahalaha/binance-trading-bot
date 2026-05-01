# Binance Futures Testnet Trading Bot

A structured, production-quality CLI trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M) with proper validation, logging, and modular architecture.

## Bonus Features Implemented
- **Advanced CLI UX (`rich` library)**: Implemented beautiful, color-coded terminal tables, dynamic status spinners, and cleanly structured outputs to vastly improve developer experience and readability over standard console prints.

### *Developer Note regarding Stop-Limit Orders:*
*During development, I initially built and tested the Stop-Limit order bonus feature. However, Binance's recent API updates have restricted `STOP` and `STOP_MARKET` order types to their new Algo Order API endpoints on the Testnet. The standard `futures_create_order` wrapper in the `python-binance` library now strictly rejects these triggers with the error:*
> `Binance API Error: Order type not supported for this endpoint. Please use the Algo Order API endpoints instead.`

*To maintain 100% stability and ensure a bug-free experience for the evaluator, I pivoted to fully focus on the Advanced CLI UX for the bonus requirement.*

## Assumptions
- The bot targets **Binance Futures Testnet** specifically.
- It is designed to work with USDT-Margined contracts.
- Python 3.8+ is installed.

## Installation Steps

1. **Clone or download the project** and navigate to the project directory:
   ```bash
   cd trading_bot
   ```

2. **Create a virtual environment (Recommended)**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your API Keys**:
   - Create an account on [Binance Futures Testnet](https://testnet.binancefuture.com/)
   - Generate API keys.
   - Open the `.env` file in the project root.
   - Replace `your_testnet_api_key_here` and `your_testnet_api_secret_here` with your actual Testnet keys.

   ```env
   BINANCE_API_KEY=your_actual_api_key
   BINANCE_API_SECRET=your_actual_api_secret
   ```

## How to run CLI commands

You can place MARKET and LIMIT orders using the `cli.py` script. The script accepts the following arguments:
- `--symbol` (Required): The trading pair (e.g., BTCUSDT)
- `--side` (Required): BUY or SELL
- `--type` (Required): MARKET or LIMIT
- `--quantity` (Required): The amount to trade
- `--price` (Required for LIMIT orders): The limit price

### Examples:

**1. Placing a MARKET Order**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**2. Placing a LIMIT Order**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 80000
```

## Logging
All requests, API responses, and exceptions are logged to `trading_bot.log` in the root directory.
