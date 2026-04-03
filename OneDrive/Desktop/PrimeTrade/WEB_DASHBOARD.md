# PrimeTrade Web Dashboard

Professional web UI for your Binance Futures trading bot.

## 🚀 Features

- **Real-time Dashboard**: Monitor your account balance, active positions, and market data
- **Trading Terminal**: Place market and limit orders with an intuitive interface
- **Order History**: Track all your trades with detailed statistics and performance metrics
- **API Settings**: Securely manage your Binance Futures API credentials

## 📋 Prerequisites

- Python 3.8+
- Binance Futures Testnet account (free)
- All dependencies from `requirements.txt`

## 🛠️ Installation

### Step 1: Install Web Dependencies

```bash
pip install Flask==3.0.0 Flask-CORS==4.0.0
```

Or update all requirements:
```bash
pip install -r requirements.txt
```

### Step 2: Set Up API Credentials

**Option A: Environment Variables (Recommended)**
```powershell
$env:BINANCE_API_KEY = "your_api_key_here"
$env:BINANCE_API_SECRET = "your_api_secret_here"
```

**Option B: Through Web UI Settings Page**
1. Start the web app
2. Go to Settings
3. Enter your credentials
4. Test connection
5. Save

### Step 3: Start the Web Server

```bash
python web_app.py
```

✅ Expected output:
```
Starting Trading Bot Web Server
Dashboard available at: http://localhost:5000
```

## 🌐 Access Dashboard

Open your browser and navigate to:
```
http://localhost:5000
```

## 📱 Pages

### Dashboard (`/`)
- View account balance and margins
- Real-time market information
- Recent trading activity
- Quick statistics

### Trading (`/orders`)
- Place market orders
- Place limit orders
- Quick amount buttons (25%, 50%, 75%, 100%)
- Live price ticker
- Order type selection

### History (`/history`)
- Complete order history
- Order status tracking
- Performance statistics
- Success rate metrics
- Buy/Sell distribution

### Settings (`/settings`)
- API key configuration
- API secret management
- Testnet mode toggle
- Connection testing
- Security information

## 🔌 API Endpoints

### Account Information
```
GET /api/status
Response: { status, connected, balance, available, timestamp }
```

### Place Order
```
POST /api/place-order
Body: { symbol, side, order_type, quantity, price }
Response: { status, message, order }
```

### Order History
```
GET /api/orders-history?limit=10
Response: { status, orders[] }
```

### Market Information
```
GET /api/market-info?symbol=BTCUSDT
Response: { status, symbol, price, change, high, low, volume }
```

### Test Connection
```
POST /api/test-connection
Body: { api_key, api_secret }
Response: { status, message, balance }
```

### Health Check
```
GET /api/health
Response: { status, timestamp, version }
```

## 🔒 Security

- Credentials stored locally via browser localStorage (client-side only)
- API calls use Flask backend with proper error handling
- CORS enabled for local development
- Sensitive operations logged securely
- All requests use HTTPS in production

## ⚙️ Configuration

### Environment Variables
```bash
BINANCE_API_KEY=your_key_here
BINANCE_API_SECRET=your_secret_here
FLASK_ENV=development  # or production
```

### Flask Configuration
The app runs on port 5000 by default. To change:

Edit `web_app.py`:
```python
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)  # Change port here
```

## 📊 Example Workflows

### Placing a Market Order
1. Go to Trading page
2. Select "BUY" side
3. Keep order type as "MARKET"
4. Select symbol (BTCUSDT)
5. Enter quantity
6. Click "Place Buy Order"
7. Check History for confirmation

### Placing a Limit Order
1. Go to Trading page
2. Select "SELL" side
3. Change order type to "LIMIT"
4. Select symbol
5. Enter price and quantity
6. Click "Place Sell Order"
7. Order appears in History with status "NEW"

### Testing Connection
1. Go to Settings
2. Enter API Key and Secret
3. Click "Test Connection"
4. If successful, you see your balance
5. Click "Save Configuration"

## 🐛 Troubleshooting

### Port Already in Use
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID with actual number)
taskkill /PID 1234 /F
```

### API Credentials Error
- Verify credentials are correct on testnet
- Ensure "Enable Futures" is enabled in API settings
- Test credentials in Settings page first

### Orders Not Showing
- Check that API credentials are saved
- Verify connection status in top bar
- Refresh the History page
- Check browser console for errors (F12)

### Styling Issues
- Clear browser cache (Ctrl+Shift+Delete)
- Restart Flask server
- Try a different browser

## 📈 Performance Tips

1. **Reduce API calls**: Decrease refresh intervals for less critical data
2. **Cache data**: Consider implementing caching for market data
3. **Optimize images**: Use webp format for better performance
4. **Minify CSS/JS**: For production deployment

## 🚀 Deployment

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 5000
CMD ["python", "web_app.py"]
```

### Production (using Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_app:app
```

## 📝 API Response Examples

### Successful Order Placement
```json
{
  "status": "success",
  "message": "Order placed successfully",
  "order": {
    "orderId": 123456789,
    "symbol": "BTCUSDT",
    "side": "BUY",
    "type": "MARKET",
    "status": "FILLED",
    "origQty": "0.01",
    "executedQty": "0.01",
    "avgPrice": "45123.45"
  }
}
```

### Error Response
```json
{
  "status": "error",
  "message": "Price is required for LIMIT orders"
}
```

## 🔄 Integration with CLI

Both CLI and Web UI share the same backend:
- `cli.py` - Command-line interface
- `web_app.py` - Web interface
- `trading_bot/` - Shared backend logic

Use either or both interchangeably!

## 📚 Additional Resources

- [Binance Futures API Docs](https://binance-docs.github.io/apidocs/futures/en/)
- [Testnet Documentation](https://testnet.binancefuture.com/en/trade/future)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 🤝 Support

For issues or questions:
1. Check logs in `logs/` directory
2. Review API responses in browser console
3. Verify API credentials and permissions
4. Check Binance status page for outages

## ⚠️ Disclaimer

This is educational software for testnet trading only. Use at your own risk. Never use real funds without thorough testing.

---

**Created for**: Primetrade.ai Hiring Application  
**Last Updated**: April 2026
