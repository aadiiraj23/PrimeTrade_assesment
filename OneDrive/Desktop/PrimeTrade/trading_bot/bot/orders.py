"""
Order management and processing
"""

import logging
from typing import Dict, Any, Optional
from decimal import Decimal
from .client import BinanceFuturesClient
from .validators import validate_order_params, ValidationError


logger = logging.getLogger("trading_bot")


class OrderManager:
    """
    Manages order placement and tracking
    """
    
    def __init__(self, client: BinanceFuturesClient):
        """
        Initialize OrderManager.
        
        Args:
            client: BinanceFuturesClient instance
        """
        self.client = client
    
    def create_and_place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: str,
        price: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Validate parameters and place an order.
        
        Args:
            symbol: Trading pair (e.g., BTCUSDT)
            side: Order side (BUY/SELL)
            order_type: Order type (MARKET/LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT orders)
            
        Returns:
            Order response from API
            
        Raises:
            ValidationError: If input validation fails
        """
        try:
            # Validate inputs
            logger.info(
                f"Validating order parameters: {symbol} {side} {order_type} {quantity}"
            )
            validated_symbol, validated_side, validated_type, validated_qty, validated_price = \
                validate_order_params(symbol, side, order_type, quantity, price)
            
            logger.info("Order parameters validated successfully")
            
            # Log order request summary
            self._log_order_request(
                validated_symbol,
                validated_side,
                validated_type,
                validated_qty,
                validated_price
            )
            
            # Place order
            order_response = self.client.place_order(
                symbol=validated_symbol,
                side=validated_side,
                order_type=validated_type,
                quantity=validated_qty,
                price=validated_price
            )
            
            # Log order response
            self._log_order_response(order_response, validated_type)
            
            return order_response
            
        except ValidationError as e:
            logger.error(f"Validation Error: {e}")
            raise
        except Exception as e:
            logger.error(f"Error placing order: {e}")
            raise
    
    @staticmethod
    def _log_order_request(
        symbol: str,
        side: str,
        order_type: str,
        quantity: Decimal,
        price: Optional[Decimal]
    ) -> None:
        """Log order request details"""
        log_msg = f"\n{'='*50}\nORDER REQUEST\n{'='*50}\n"
        log_msg += f"Symbol:     {symbol}\n"
        log_msg += f"Side:       {side}\n"
        log_msg += f"Type:       {order_type}\n"
        log_msg += f"Quantity:   {quantity}\n"
        if price:
            log_msg += f"Price:      {price}\n"
        log_msg += "=" * 50
        logger.info(log_msg)
    
    @staticmethod
    def _log_order_response(order: Dict[str, Any], order_type: str) -> None:
        """Log order response details"""
        log_msg = f"\n{'='*50}\nORDER RESPONSE\n{'='*50}\n"
        log_msg += f"Order ID:       {order.get('orderId', 'N/A')}\n"
        log_msg += f"Symbol:         {order.get('symbol', 'N/A')}\n"
        log_msg += f"Side:           {order.get('side', 'N/A')}\n"
        log_msg += f"Type:           {order.get('type', 'N/A')}\n"
        log_msg += f"Status:         {order.get('status', 'N/A')}\n"
        log_msg += f"Quantity:       {order.get('origQty', 'N/A')}\n"
        log_msg += f"Executed Qty:   {order.get('executedQty', 'N/A')}\n"
        
        if order_type == "MARKET":
            log_msg += f"Avg Price:      {order.get('avgPrice', 'N/A')}\n"
        else:
            log_msg += f"Price:          {order.get('price', 'N/A')}\n"
        
        log_msg += f"Time:           {order.get('time', 'N/A')}\n"
        log_msg += f"Update Time:    {order.get('updateTime', 'N/A')}\n"
        log_msg += "=" * 50
        logger.info(log_msg)
    
    def format_order_output(self, order: Dict[str, Any]) -> str:
        """
        Format order response for console display.
        
        Args:
            order: Order response dictionary
            
        Returns:
            Formatted string for display
        """
        output = "\n" + "="*60 + "\n"
        output += "✓ ORDER PLACED SUCCESSFULLY\n"
        output += "="*60 + "\n"
        output += f"Order ID:       {order.get('orderId', 'N/A')}\n"
        output += f"Symbol:         {order.get('symbol', 'N/A')}\n"
        output += f"Side:           {order.get('side', 'N/A')}\n"
        output += f"Type:           {order.get('type', 'N/A')}\n"
        output += f"Status:         {order.get('status', 'N/A')}\n"
        output += f"Quantity:       {order.get('origQty', 'N/A')}\n"
        output += f"Executed Qty:   {order.get('executedQty', 'N/A')}\n"
        output += f"Avg Price:      {order.get('avgPrice', 'N/A')}\n"
        output += "="*60 + "\n"
        return output
