"""
Input validation for trading bot orders
"""

import re
from typing import Tuple
from decimal import Decimal, InvalidOperation


class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass


def validate_symbol(symbol: str) -> str:
    """
    Validate trading pair symbol.
    
    Args:
        symbol: Trading pair (e.g., BTCUSDT)
        
    Returns:
        Validated symbol in uppercase
        
    Raises:
        ValidationError: If symbol is invalid
    """
    symbol = symbol.strip().upper()
    
    if not symbol:
        raise ValidationError("Symbol cannot be empty")
    
    # Check valid symbol format (letters and digits, typically ending in USDT or BUSD)
    if not re.match(r"^[A-Z0-9]{6,12}$", symbol):
        raise ValidationError(
            f"Invalid symbol format: {symbol}. Expected format like BTCUSDT or ETHUSDT"
        )
    
    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side (BUY or SELL).
    
    Args:
        side: Order side
        
    Returns:
        Validated side in uppercase
        
    Raises:
        ValidationError: If side is invalid
    """
    side = side.strip().upper()
    
    if side not in ("BUY", "SELL"):
        raise ValidationError(f"Invalid side: {side}. Must be BUY or SELL")
    
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.
    
    Args:
        order_type: Order type (MARKET or LIMIT)
        
    Returns:
        Validated order type in uppercase
        
    Raises:
        ValidationError: If order type is invalid
    """
    order_type = order_type.strip().upper()
    
    if order_type not in ("MARKET", "LIMIT"):
        raise ValidationError(f"Invalid order type: {order_type}. Must be MARKET or LIMIT")
    
    return order_type


def validate_quantity(quantity: str) -> Decimal:
    """
    Validate order quantity.
    
    Args:
        quantity: Order quantity
        
    Returns:
        Validated quantity as Decimal
        
    Raises:
        ValidationError: If quantity is invalid
    """
    try:
        qty = Decimal(quantity.strip())
    except (InvalidOperation, ValueError):
        raise ValidationError(f"Invalid quantity: {quantity}. Must be a valid number")
    
    if qty <= 0:
        raise ValidationError(f"Quantity must be greater than 0, got {qty}")
    
    return qty


def validate_price(price: str) -> Decimal:
    """
    Validate order price (for limit orders).
    
    Args:
        price: Order price
        
    Returns:
        Validated price as Decimal
        
    Raises:
        ValidationError: If price is invalid
    """
    try:
        p = Decimal(price.strip())
    except (InvalidOperation, ValueError):
        raise ValidationError(f"Invalid price: {price}. Must be a valid number")
    
    if p <= 0:
        raise ValidationError(f"Price must be greater than 0, got {p}")
    
    return p


def validate_order_params(
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: str = None
) -> Tuple[str, str, str, Decimal, Decimal]:
    """
    Validate all order parameters together.
    
    Args:
        symbol: Trading pair symbol
        side: Order side (BUY/SELL)
        order_type: Order type (MARKET/LIMIT)
        quantity: Order quantity
        price: Order price (required for LIMIT orders)
        
    Returns:
        Tuple of validated parameters
        
    Raises:
        ValidationError: If any parameter is invalid
    """
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_type = validate_order_type(order_type)
    validated_qty = validate_quantity(quantity)
    
    if validated_type == "LIMIT":
        if price is None or price.strip() == "":
            raise ValidationError("Price is required for LIMIT orders")
        validated_price = validate_price(price)
    else:
        validated_price = None
    
    return validated_symbol, validated_side, validated_type, validated_qty, validated_price
