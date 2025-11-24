# Crypto Price Alert Bot 🚀

A Python bot that tracks cryptocurrency prices in real-time using the CoinGecko API and sends alerts (via Console or Telegram) when a target price is reached.

## Features
- **Live Data:** Fetches real-time prices from CoinGecko (no API key required for basic usage).
- **Custom Alerts:** Set your own price thresholds for Bitcoin, Ethereum, or any other coin.
- **Telegram Integration:** Can be easily configured to send push notifications to your phone.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/yourusername/crypto-bot.git
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  Open `main.py`.
2.  Set `CRYPTO_ID` to your desired coin (e.g., `bitcoin`, `ethereum`, `solana`).
3.  Set `TARGET_PRICE` for the alert.
4.  (Optional) Add your Telegram Bot Token and Chat ID to receive real notifications.
5.  Run the bot:
    ```bash
    python main.py
    ```

## API
This project uses the free [CoinGecko API](https://www.coingecko.com/en/api).
