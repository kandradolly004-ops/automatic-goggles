from binance.client import Client

API_KEY = "your_api_keys"
API_SECRET = "your_secret_keys"

client = Client(API_KEY, API_SECRET)
client.FUTURES_URL = "https://testnet.binancefuture.com"

side = input("Enter BUY or SELL: ").upper()

try:
    order = client.futures_create_order(
        symbol="BTCUSDT",
        side=side,
        type="MARKET",
        quantity=0.001
    )

    print(f"{side} Order placed successfully ✅")
    print(order)

except Exception as e:
    print("Error:", e)
