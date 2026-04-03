# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Set Up Binance Testnet Account
1. Visit: https://testnet.binancefuture.com
2. Register for a free testnet account
3. Go to API Management (User Center → API Management)
4. Create a new API key
5. Enable "Enable Futures"
6. Copy your API Key and Secret Key

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Set Environment Variables

**Windows (PowerShell):**
```powershell
$env:BINANCE_API_KEY = "paste_your_api_key_here"
$env:BINANCE_API_SECRET = "paste_your_api_secret_here"
```

**Windows (Command Prompt):**
```cmd
set BINANCE_API_KEY=paste_your_api_key_here
set BINANCE_API_SECRET=paste_your_api_secret_here
```

**Linux/macOS:**
```bash
export BINANCE_API_KEY="paste_your_api_key_here"
export BINANCE_API_SECRET="paste_your_api_secret_here"
```

### Step 4: Place Your First Order

**Market Order (BUY):**
```bash
python cli.py BUY MARKET BTCUSDT 0.01
```

**Limit Order (SELL):**
```bash
python cli.py SELL LIMIT ETHUSDT 1.5 2000
```

### Step 5: Check Logs
```bash
# View the latest log file
type logs\trading_bot_*.log  # Windows
tail logs/trading_bot_*.log   # Linux/macOS
```

---

## 📋 Command Syntax

```
python cli.py <SIDE> <TYPE> <SYMBOL> <QUANTITY> [PRICE]
```

- **SIDE**: `BUY` or `SELL`
- **TYPE**: `MARKET` or `LIMIT`
- **SYMBOL**: Trading pair (e.g., `BTCUSDT`, `ETHUSDT`)
- **QUANTITY**: Amount to trade (e.g., `0.01`, `1.5`)
- **PRICE**: Price for limit orders (required if TYPE=LIMIT)

---

## ✅ Success Indicators

After placing an order, you should see:
- ✓ Clear order confirmation with Order ID
- ✓ Order status (FILLED for market, NEW for limit)
- ✓ Executed quantity and average price
- ✓ Log file created in `logs/` directory

---

## ❌ Common Issues

| Issue | Solution |
|-------|----------|
| "API credentials not found" | Set BINANCE_API_KEY and BINANCE_API_SECRET environment variables |
| "Invalid symbol format" | Use valid symbols like BTCUSDT, ETHUSDT |
| "Price is required" | Limit orders need a price argument |
| "Quantity must be greater than 0" | Enter a positive number |

---

## 📚 Logging

The bot creates timestamped log files in the `logs/` directory:
- `trading_bot_YYYYMMDD_HHMMSS.log`
- Contains all API requests, responses, and errors
- Useful for debugging and verification

---

## 🔗 Next Steps

1. Review the [README.md](README.md) for detailed documentation
2. Check sample log files in `logs/` directory
3. Explore `trading_bot/bot/` for the code structure
4. Run more orders to test different scenarios

Happy trading! 🎯
