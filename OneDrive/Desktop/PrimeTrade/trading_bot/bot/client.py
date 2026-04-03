"""
Binance Futures API client wrapper
"""

import logging
from typing import Dict, Any, Optional
from decimal import Decimal
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException


logger = logging.getLogger("trading_bot")


class BinanceFuturesClient:
    """
    Wrapper for Binance Futures Testnet API interactions
    """
    
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        """
        Initialize Binance Futures client.
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
            testnet: Whether to use testnet (default: True)
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        
        # Initialize client
        self.client = Client(
            api_key=api_key,
            api_secret=api_secret,
            testnet=testnet
        )
        
        logger.info(f"Binance Futures Client initialized (testnet={testnet})")
    
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: Decimal
    ) -> Dict[str, Any]:
        """
        Place a market order on Binance Futures.
        
        Args:
            symbol: Trading pair (e.g., BTCUSDT)
            side: Order side (BUY or SELL)
            quantity: Order quantity
            
        Returns:
            Order response from API
            
        Raises:
            BinanceAPIException: If API call fails
            BinanceOrderException: If order placement fails
        """
        try:
            logger.info(
                f"Placing MARKET order: {side} {quantity} {symbol}"
            )
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=float(quantity)
            )
            
            logger.info(f"Market order placed successfully: {order}")
            return order
            
        except BinanceAPIException as e:
            error_msg = f"Binance API Error: {e.status_code} - {e.message}"
            logger.error(error_msg)
            raise
        except BinanceOrderException as e:
            error_msg = f"Binance Order Error: {e}"
            logger.error(error_msg)
            raise
        except Exception as e:
            error_msg = f"Unexpected error placing market order: {e}"
            logger.error(error_msg)
            raise
    
    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: Decimal,
        price: Decimal
    ) -> Dict[str, Any]:
        """
        Place a limit order on Binance Futures.
        
        Args:
            symbol: Trading pair (e.g., BTCUSDT)
            side: Order side (BUY or SELL)
            quantity: Order quantity
            price: Order price
            
        Returns:
            Order response from API
            
        Raises:
            BinanceAPIException: If API call fails
            BinanceOrderException: If order placement fails
        """
        try:
            logger.info(
                f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}"
            )
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",  # Good Till Cancel
                quantity=float(quantity),
                price=float(price)
            )
            
            logger.info(f"Limit order placed successfully: {order}")
            return order
            
        except BinanceAPIException as e:
            error_msg = f"Binance API Error: {e.status_code} - {e.message}"
            logger.error(error_msg)
            raise
        except BinanceOrderException as e:
            error_msg = f"Binance Order Error: {e}"
            logger.error(error_msg)
            raise
        except Exception as e:
            error_msg = f"Unexpected error placing limit order: {e}"
            logger.error(error_msg)
            raise
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: Decimal,
        price: Optional[Decimal] = None
    ) -> Dict[str, Any]:
        """
        Place an order on Binance Futures.
        
        Args:
            symbol: Trading pair (e.g., BTCUSDT)
            side: Order side (BUY or SELL)
            order_type: Order type (MARKET or LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT orders)
            
        Returns:
            Order response from API
            
        Raises:
            ValueError: If parameters are invalid
            BinanceAPIException: If API call fails
        """
        if order_type == "MARKET":
            return self.place_market_order(symbol, side, quantity)
        elif order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            return self.place_limit_order(symbol, side, quantity, price)
        else:
            raise ValueError(f"Invalid order type: {order_type}")
    
    def get_account_balance(self) -> Dict[str, Any]:
        """
        Get account balance and position information.
        
        Returns:
            Account information from API
        """
        try:
            logger.info("Fetching account balance")
            account = self.client.futures_account()
            return account
        except Exception as e:
            logger.error(f"Error fetching account balance: {e}")
            raise
    
    def get_order_status(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Get order status.
        
        Args:
            symbol: Trading pair
            order_id: Order ID
            
        Returns:
            Order status from API
        """
        try:
            logger.info(f"Fetching order status: {symbol} - Order ID: {order_id}")
            order = self.client.futures_get_order(symbol=symbol, orderId=order_id)
            return order
        except Exception as e:
            logger.error(f"Error fetching order status: {e}")
            raise
