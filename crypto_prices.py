import requests
import sys
API = "https://api.coingecko.com/api/v3/simple/price"
def get_prices(coins, vs_currency="usd"):
    ids = ",".join(coins)
    params = {"ids": ids, "vs_currencies": vs_currency, "include_24hr_change": "true"}
    try:
        resp = requests.get(API, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print("Error fetching data:", e)
        return None
def main():
    coins_input = input("Enter coin ids (comma separated, e.g. bitcoin,ethereum): ").strip()
    coins = [c.strip() for c in coins_input.split(",") if c.strip()]
    vs = input("VS currency (default usd): ").strip() or "usd"
    data = get_prices(coins, vs)
    if not data:
        print("No data returned.")
        return
    for coin, info in data.items():
        price = info.get(vs)
        change = info.get(f"{vs}_24h_change")
        print(f"{coin}: {price} {vs} (24h change: {change})")
if __name__ == "__main__":
    main()