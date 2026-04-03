"""
Flask web server for Trading Bot Dashboard
Integrates with the existing trading bot backend
"""

import os
import json
import logging
from datetime import datetime
from decimal import Decimal
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

from trading_bot.bot.logging_config import setup_logging
from trading_bot.bot.client import BinanceFuturesClient
from trading_bot.bot.orders import OrderManager
from trading_bot.bot.validators import ValidationError, validate_order_params


# Setup logging
logger = setup_logging()

# Initialize Flask app
app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)

# Store active client and order manager
_client = None
_order_manager = None
_orders_history = []


def get_client():
    """Get or create client instance"""
    global _client, _order_manager
    
    if _client is None:
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not api_key or not api_secret:
            return None
        
        try:
            _client = BinanceFuturesClient(
                api_key=api_key,
                api_secret=api_secret,
                testnet=True
            )
            _order_manager = OrderManager(_client)
            logger.info("Binance client initialized via web app")
        except Exception as e:
            logger.error(f"Failed to initialize client: {e}")
            _client = None
            _order_manager = None
    
    return _client


# ==================== Routes ====================

@app.route('/')
def dashboard():
    """Dashboard page"""
    return render_template('dashboard.html')


@app.route('/orders')
def orders():
    """Orders/Trading page"""
    return render_template('orders.html')


@app.route('/history')
def history():
    """History page"""
    return render_template('history.html')


@app.route('/settings')
def settings():
    """Settings page"""
    return render_template('settings.html')


# ==================== API Endpoints ====================

@app.route('/api/status', methods=['GET'])
def get_status():
    """Get connection status and account info"""
    try:
        client = get_client()
        
        if not client:
            return jsonify({
                'status': 'error',
                'connected': False,
                'message': 'API credentials not configured'
            }), 401
        
        try:
            account = client.get_account_balance()
            
            total_balance = float(account.get('totalWalletBalance', 0))
            available = float(account.get('availableBalance', 0))
            
            return jsonify({
                'status': 'success',
                'connected': True,
                'balance': total_balance,
                'available': available,
                'timestamp': datetime.now().isoformat()
            })
        except Exception as e:
            logger.error(f"Account fetch error: {e}")
            return jsonify({
                'status': 'error',
                'connected': False,
                'message': str(e)
            }), 500
    
    except Exception as e:
        logger.error(f"Status check error: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/place-order', methods=['POST'])
def place_order():
    """Place a trading order"""
    try:
        data = request.get_json()
        
        # Extract parameters
        symbol = data.get('symbol', 'BTCUSDT').upper()
        side = data.get('side', 'BUY').upper()
        order_type = data.get('order_type', 'MARKET').upper()
        quantity = data.get('quantity')
        price = data.get('price')
        
        if not quantity:
            return jsonify({
                'status': 'error',
                'message': 'Quantity is required'
            }), 400
        
        # Validate inputs
        try:
            validated_symbol, validated_side, validated_type, validated_qty, validated_price = \
                validate_order_params(symbol, side, order_type, quantity, price)
        except ValidationError as e:
            logger.warning(f"Validation error: {e}")
            return jsonify({
                'status': 'error',
                'message': str(e)
            }), 400
        
        # Get client
        client = get_client()
        if not client:
            return jsonify({
                'status': 'error',
                'message': 'API credentials not configured'
            }), 401
        
        # Place order
        try:
            order_manager = OrderManager(client)
            order_response = order_manager.create_and_place_order(
                symbol=validated_symbol,
                side=validated_side,
                order_type=validated_type,
                quantity=str(validated_qty),
                price=str(validated_price) if validated_price else None
            )
            
            # Add to history
            _orders_history.insert(0, {
                'orderId': order_response.get('orderId'),
                'symbol': order_response.get('symbol'),
                'side': order_response.get('side'),
                'type': order_response.get('type'),
                'status': order_response.get('status'),
                'price': order_response.get('price'),
                'quantity': order_response.get('origQty'),
                'executedQty': order_response.get('executedQty'),
                'timestamp': datetime.now().isoformat()
            })
            
            logger.info(f"Order placed via web: {order_response.get('orderId')}")
            
            return jsonify({
                'status': 'success',
                'message': 'Order placed successfully',
                'order': order_response
            }), 201
        
        except Exception as e:
            logger.error(f"Order placement error: {e}")
            return jsonify({
                'status': 'error',
                'message': f'Failed to place order: {str(e)}'
            }), 500
    
    except Exception as e:
        logger.error(f"Request processing error: {e}")
        return jsonify({
            'status': 'error',
            'message': 'Internal server error'
        }), 500


@app.route('/api/orders-history', methods=['GET'])
def get_orders_history():
    """Get order history"""
    try:
        limit = request.args.get('limit', 10, type=int)
        return jsonify({
            'status': 'success',
            'orders': _orders_history[:limit]
        })
    except Exception as e:
        logger.error(f"History fetch error: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/market-info', methods=['GET'])
def get_market_info():
    """Get current market information"""
    try:
        symbol = request.args.get('symbol', 'BTCUSDT').upper()
        
        client = get_client()
        if not client:
            return jsonify({
                'status': 'error',
                'message': 'API credentials not configured'
            }), 401
        
        try:
            # Get ticker info
            ticker = client.client.futures_symbol_ticker(symbol=symbol)
            
            return jsonify({
                'status': 'success',
                'symbol': symbol,
                'price': ticker.get('lastPrice'),
                'change': ticker.get('priceChangePercent'),
                'high': ticker.get('highPrice'),
                'low': ticker.get('lowPrice'),
                'volume': ticker.get('volume')
            })
        except Exception as e:
            logger.error(f"Market info error: {e}")
            return jsonify({
                'status': 'error',
                'message': str(e)
            }), 500
    
    except Exception as e:
        logger.error(f"Request error: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/test-connection', methods=['POST'])
def test_connection():
    """Test API connection and credentials"""
    try:
        api_key = request.get_json().get('api_key')
        api_secret = request.get_json().get('api_secret')
        
        if not api_key or not api_secret:
            return jsonify({
                'status': 'error',
                'message': 'API key and secret are required'
            }), 400
        
        try:
            test_client = BinanceFuturesClient(
                api_key=api_key,
                api_secret=api_secret,
                testnet=True
            )
            
            # Test with account call
            account = test_client.get_account_balance()
            
            logger.info("API credentials validated successfully")
            
            return jsonify({
                'status': 'success',
                'message': 'Connection successful',
                'balance': float(account.get('totalWalletBalance', 0))
            })
        
        except Exception as e:
            logger.error(f"Connection test failed: {e}")
            return jsonify({
                'status': 'error',
                'message': f'Connection failed: {str(e)}'
            }), 401
    
    except Exception as e:
        logger.error(f"Test error: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })


# ==================== Error Handlers ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'status': 'error', 'message': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal error: {error}")
    return jsonify({'status': 'error', 'message': 'Internal server error'}), 500


# ==================== Main ====================

if __name__ == '__main__':
    logger.info("Starting Trading Bot Web Server")
    logger.info("Dashboard available at: http://localhost:5000")
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        use_reloader=False
    )
