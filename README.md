samsung_auto_trader/
│
├── config.py          # Centralized configuration (URLs, TR_IDs, constants, secrets)
├── logger.py          # Custom logging setup to handle formatted console/file output
├── auth.py            # Token generation, caching, and reuse logic
├── api_client.py      # Base HTTP client managing requests, headers, and rate-limit delays
├── market_data.py     # Functions to fetch current stock prices
├── account.py         # Functions to fetch account balances and holdings
├── orders.py          # Functions to execute buy and sell orders
├── trader.py          # Core trading loop, time window management, and execution logic
├── main.py            # Application entry point
├── token_cache.json   # Auto-generated file to store the daily OAuth token
├── requirements.txt   # Python dependencies
└── README.md          # Execution and setup instructions

# Samsung Auto Trader (Mock API)

A simple, polling-based Python automated trading script for Samsung Electronics (005930) using the Korea Investment & Securities (KIS) Open API in a mock trading environment.

## Features
- **Strict Rate Limiting:** Designed to poll conservatively (every 15s) and enforce delays between HTTP requests to avoid KIS API bans.
- **Token Caching:** Automatically caches OAuth tokens locally to ensure same-day reuse.
- **Verification by Holdings:** Verifies order execution by actively comparing account balance and stock holdings before and after orders.
- **Safe Bounds:** Strictly trades between 09:10 AM and 03:30 PM.

## Setup Instructions

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
