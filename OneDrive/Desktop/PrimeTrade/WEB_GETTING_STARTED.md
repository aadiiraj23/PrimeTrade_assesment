# 🌐 PrimeTrade Web Dashboard - Getting Started

Your trading bot now has a professional web interface! Here's how to get started.

## ⚡ Quick Start (2 minutes)

### 1. Install Web Dependencies
```powershell
pip install Flask==3.0.0 Flask-CORS==4.0.0
```

### 2. Start the Server  

**Option A: PowerShell (Recommended)**
```powershell
.\start_web.ps1
```

**Option B: Batch File**
```cmd
start_web.bat
```

**Option C: Direct Python**
```powershell
python web_app.py
```

### 3. Open Dashboard
```
http://localhost:5000
```

✅ **Done!** Your trading dashboard is live.

---

## 📱 Dashboard Overview

### 🏠 Dashboard Page (`/`)
**Real-time account overview**
- Total USDT-M balance
- Today's PNL
- Active margins
- Live BTC market data
- Recent trading activity

**Use this to**: Monitor your account at a glance

### 💱 Trading Page (`/orders`)
**Place orders directly**
- Market and Limit order types
- Quick amount buttons (25%, 50%, 75%, 100%)
- Real-time price ticker
- Support for multiple symbols (BTC, ETH, BNB, SOL)
- Estimated margin display

**Use this to**: Execute trades with an intuitive interface

### 📊 History Page (`/history`)
**Track your trading history**
- Complete order log with timestamps
- Order status (FILLED, CANCELED, etc.)
- Success rate metrics
- Buy/Sell distribution
- Total orders count

**Use this to**: Analyze your trading performance

### ⚙️ Settings Page (`/settings`)
**Configure your API**
- Enter Binance API credentials
- Test connection
- Testnet mode toggle
- Connection status display
- Getting started guide

**Use this to**: Set up and manage your API keys

---

## 🔑 Setting Up API Credentials

### Method 1: Environment Variables (Recommend)
```powershell
# PowerShell
$env:BINANCE_API_KEY = "your_api_key_here"
$env:BINANCE_API_SECRET = "your_api_secret_here"
```

### Method 2: Through Web UI
1. Go to **Settings** (`http://localhost:5000/settings`)
2. Enter your Binance Testnet API Key
3. Enter your Binance Testnet API Secret
4. Click **Test Connection**
5. Click **Save Configuration**

### Method 3: Check Testnet Credentials
1. Visit: https://testnet.binancefuture.com
2. Go to **User Center → API Management**
3. Create new API Key if needed
4. Enable "Enable Futures"
5. Copy credentials to Settings page

---

## 🚀 Workflow Examples

### Example 1: Place a Market Order

```
1. Open http://localhost:5000/orders
2. Select "BUY" side
3. Keep "MARKET" order type
4. Select "BTCUSDT" from symbols
5. Enter quantity: 0.01
6. Click "Place Buy Order"
7. See order confirmation message
8. Check History page for details
```

### Example 2: Place a Limit Order

```
1. Open http://localhost:5000/orders
2. Select "SELL" side
3. Change to "LIMIT" order type
4. Select "ETHUSDT" from symbols
5. Enter price: 2000
6. Enter quantity: 1.5
7. Click "Place Sell Order"
8. Order appears in History with "NEW" status
```

### Example 3: Monitor Performance

```
1. Open dashboard: http://localhost:5000
2. View total balance and today's PNL
3. Click "VIEW ALL" to see recent activity
4. Go to History page for detailed stats
5. Check success rate and order distribution
```

---

## 🔌 API Integration

The web dashboard connects to your existing CLI bot via REST API endpoints:

### Available Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/status` | GET | Account balance and connection |
| `/api/place-order` | POST | Place market or limit order |
| `/api/orders-history` | GET | Retrieve order history |
| `/api/market-info` | GET | Get current market price |
| `/api/test-connection` | POST | Validate API credentials |
| `/api/health` | GET | Service health check |

### Example: Using the API

```bash
# Get account status
curl http://localhost:5000/api/status

# Place an order
curl -X POST http://localhost:5000/api/place-order \
  -H "Content-Type: application/json" \
  -d '{
    "symbol": "BTCUSDT",
    "side": "BUY",
    "order_type": "MARKET",
    "quantity": "0.01"
  }'

# Get order history
curl http://localhost:5000/api/orders-history?limit=10
```

---

## 🔒 Security Notes

✅ **Your API keys are safe because:**
- Stored locally in browser localStorage
- Never sent to external servers
- Only used for API calls to Binance
- Encrypted credentials handling
- Testnet-only (no real funds)

⚠️ **Best practices:**
- Use Testnet credentials only
- Never enable "Withdraw" permission
- Restrict IP addresses in Binance API settings
- Re-create API keys if compromised
- Use unique API key for trading bot

---

## 🐛 Common Issues

### "Port 5000 already in use"
```powershell
# Find and kill the process
netstat -ano | findstr :5000
taskkill /PID 1234 /F

# Or run on different port
# Edit web_app.py and change: app.run(port=8000)
```

### "API credentials not recognized"
- Verify you're using **Testnet** credentials
- Enable "Enable Futures" in API settings
- Click "Test Connection" in Settings
- Check API logs: https://testnet.binancefuture.com

### "Dashboard shows OFFLINE"
- Check your internet connection
- Verify Binance status: https://status.binance.com
- Restart the Flask server
- Check API key validity

### Orders not appearing in History
- Refresh the History page (f5)
- Check browser console (F12)
- Verify API credentials are saved
- Check server logs for errors

---

## 📊 Real-time Features

### Auto-refresh
- Dashboard updates every 5 seconds
- History refreshes every 5 seconds
- Market data refreshed dynamically
- Connection status checked every 30 seconds

### Live Data
- Real-time price ticker
- Account balance updates
- Order status tracking
- Performance statistics

---

## 🎨 UI Features

- **Dark Mode**: Professional dark theme optimized for trading
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Material Icons**: Clean, modern interface
- **Real-time Status**: Connection indicator in header
- **Quick Actions**: One-click order placement
- **Data Tables**: Sortable, searchable history

---

## 🚀 Advanced Usage

### Combine CLI and Web UI

You can use **both simultaneously**:

```powershell
# Terminal 1: Start Web Dashboard
python web_app.py

# Terminal 2: Use CLI
python cli.py BUY MARKET BTCUSDT 0.01
```

Both will log to the same files and share order history!

### Custom Deployment

**Using Gunicorn (Production)**
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_app:app
```

**Using Docker**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 5000
CMD ["python", "web_app.py"]
```

**Nginx Reverse Proxy**
```nginx
server {
    listen 80;
    server_name trading-bot.local;
    
    location / {
        proxy_pass http://localhost:5000;
    }
}
```

---

## 📱 Mobile Access

Access your dashboard from any device on the same network:

```
http://<your-computer-ip>:5000
```

Example: `http://192.168.1.100:5000`

---

## 💡 Tips & Tricks

### Keyboard Shortcuts
- Press `Enter` on Settings page to test connection
- Click refresh icons to manually update data
- Use browser back/forward for navigation

### Time Savers
- Use 100% button to place maximum order
- Save frequently-used symbols as favorites
- Check History regularly to track patterns
- Test connection before placing large orders

### Monitoring
- Keep dashboard open during trading
- Set browser tab to reload automatically
- Use success rate to identify patterns
- Review history for performance analysis

---

## 📞 Support

**Getting Help:**
1. Check the logs in `logs/` directory
2. Review browser console (F12 → Console)
3. Verify API credentials in Settings
4. Restart Flask server: `python web_app.py`
5. Check Binance status: https://status.binance.com

**Common Links:**
- [Binance Futures API Docs](https://binance-docs.github.io/apidocs/futures/en/)
- [Testnet Dashboard](https://testnet.binancefuture.com)
- [API Management](https://testnet.binancefuture.com/en/usersCenter/api-management)

---

## 📋 File Structure

```
PrimeTrade/
├── web_app.py                    # Flask server
├── start_web.py                  # Python startup script
├── start_web.bat                 # Windows batch starter
├── start_web.ps1                 # PowerShell starter
├── WEB_DASHBOARD.md              # Full documentation
├── templates/                    # HTML templates
│   ├── base.html                # Base template
│   ├── dashboard.html           # Dashboard page
│   ├── orders.html              # Trading page
│   ├── history.html             # History page
│   └── settings.html            # Settings page
├── static/                       # Static assets
│   ├── css/                     # Stylesheets (auto-generated)
│   └── js/
│       └── main.js              # Shared JavaScript
└── logs/                         # Trading logs
```

---

## ✨ Next Steps

1. ✅ Start the web server
2. ✅ Configure API credentials
3. ✅ Test connection
4. ✅ Place a test order
5. ✅ Check order history
6. ✅ Monitor performance

**You're ready to trade!** 🚀

---

**Version**: 1.0  
**Last Updated**: April 2026  
**For**: Primetrade.ai Hiring Application
