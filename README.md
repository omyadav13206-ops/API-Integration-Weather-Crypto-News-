# API-Integration-Weather-Crypto-News-
Goal: Fetch API data using requests and display results. Requirements: use requests, parse JSON, add
search/filter. This example uses a free public API for cryptocurrency prices (CoinGecko) which requires no API
key.

Approach: - Use requests to call CoinGecko's simple price API. - Provide a small CLI to query multiple coins and
filter by currency. - Print formatted output

Sample usage: $ python crypto_prices.py Enter coin ids (comma separated, e.g. bitcoin,ethereum):
bitcoin,ethereum VS currency (default usd): bitcoin: 45000.12 usd (24h change: -1.23) ethereum: 3200.45 usd
(24h change: 0.56) Note: If using Weather or News APIs, replace the API endpoint and parsing accordingly and
follow API key requirements
