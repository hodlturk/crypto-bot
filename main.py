import requests
import time

# Configuration
CRYPTO_ID = "bitcoin" # CoinGecko ID
CURRENCY = "usd"
TARGET_PRICE = 95000 # Alert if price drops below this
CHECK_INTERVAL = 60 # Seconds

# Telegram Configuration (Optional - Print to console if not used)
TELEGRAM_BOT_TOKEN = "YOUR_BOT_TOKEN"
TELEGRAM_CHAT_ID = "YOUR_CHAT_ID"

def get_crypto_price():
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={CRYPTO_ID}&vs_currencies={CURRENCY}"
    try:
        response = requests.get(url)
        data = response.json()
        price = data[CRYPTO_ID][CURRENCY]
        return price
    except Exception as e:
        print(f"Error fetching price: {e}")
        return None

def send_telegram_alert(message):
    if TELEGRAM_BOT_TOKEN == "YOUR_BOT_TOKEN":
        print(f"[SIMULATED TELEGRAM ALERT]: {message}")
        return

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message
    }
    try:
        requests.post(url, json=payload)
        print("Telegram alert sent!")
    except Exception as e:
        print(f"Error sending Telegram alert: {e}")

if __name__ == "__main__":
    print(f"Starting Crypto Bot... Monitoring {CRYPTO_ID} for price < ${TARGET_PRICE}")
    
    while True:
        price = get_crypto_price()
        
        if price:
            print(f"Current {CRYPTO_ID} price: ${price}")
            
            if price < TARGET_PRICE:
                msg = f"🚨 ALERT! {CRYPTO_ID} dropped to ${price}!"
                send_telegram_alert(msg)
                # Optional: Sleep longer after an alert to avoid spamming
                time.sleep(300) 
        
        time.sleep(CHECK_INTERVAL)
