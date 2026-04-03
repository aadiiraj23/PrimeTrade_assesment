"""
Example usage of the trading bot
"""

import os
from trading_bot.bot.logging_config import setup_logging
from trading_bot.bot.client import BinanceFuturesClient
from trading_bot.bot.orders import OrderManager

# Setup logging
logger = setup_logging()

def main():
    """Example: Place a market order and a limit order"""
    
    try:
        # Get API credentials
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not api_key or not api_secret:
            print("Error: API credentials not found in environment variables")
            return
        
        # Initialize client
        client = BinanceFuturesClient(
            api_key=api_key,
            api_secret=api_secret,
            testnet=True
        )
        
        # Initialize order manager
        order_manager = OrderManager(client)
        
        print("\n" + "="*60)
        print("TRADING BOT EXAMPLE")
        print("="*60)
        
        # Example 1: Market Order
        print("\n[Example 1] Placing MARKET BUY order...")
        try:
            market_order = order_manager.create_and_place_order(
                symbol="BTCUSDT",
                side="BUY",
                order_type="MARKET",
                quantity="0.01"
            )
            print(order_manager.format_order_output(market_order))
        except Exception as e:
            print(f"Market order failed: {e}")
        
        # Example 2: Limit Order
        print("\n[Example 2] Placing LIMIT SELL order...")
        try:
            limit_order = order_manager.create_and_place_order(
                symbol="ETHUSDT",
                side="SELL",
                order_type="LIMIT",
                quantity="1.5",
                price="2000"
            )
            print(order_manager.format_order_output(limit_order))
        except Exception as e:
            print(f"Limit order failed: {e}")
        
        print("\n" + "="*60)
        print("Check logs/ directory for detailed logs")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"Error: {e}")
        logger.error(f"Example error: {e}", exc_info=True)

if __name__ == "__main__":
    main()
