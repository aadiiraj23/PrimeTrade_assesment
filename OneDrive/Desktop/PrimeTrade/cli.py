"""
CLI interface for the trading bot
"""

import argparse
import sys
import os
import logging
from typing import Optional

from trading_bot.bot.logging_config import setup_logging
from trading_bot.bot.client import BinanceFuturesClient
from trading_bot.bot.orders import OrderManager
from trading_bot.bot.validators import ValidationError


def get_api_credentials() -> tuple[str, str]:
    """
    Get API credentials from environment variables.
    
    Returns:
        Tuple of (api_key, api_secret)
        
    Raises:
        ValueError: If credentials are not set
    """
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        raise ValueError(
            "Binance API credentials not found.\n"
            "Please set BINANCE_API_KEY and BINANCE_API_SECRET environment variables.\n"
            "Visit: https://testnet.binancefuture.com/en/usersCenter/api-management"
        )
    
    return api_key, api_secret


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure the argument parser.
    
    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        description="Trading Bot for Binance Futures Testnet",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Place a MARKET BUY order:
    python -m trading_bot.cli BUY MARKET BTCUSDT 0.01
    
  Place a LIMIT SELL order:
    python -m trading_bot.cli SELL LIMIT ETHUSDT 1.5 1500
        """
    )
    
    # Positional arguments
    parser.add_argument(
        "side",
        help="Order side: BUY or SELL"
    )
    parser.add_argument(
        "order_type",
        help="Order type: MARKET or LIMIT"
    )
    parser.add_argument(
        "symbol",
        help="Trading pair symbol (e.g., BTCUSDT, ETHUSDT)"
    )
    parser.add_argument(
        "quantity",
        help="Order quantity"
    )
    parser.add_argument(
        "price",
        nargs="?",
        default=None,
        help="Order price (required for LIMIT orders)"
    )
    
    # Optional arguments
    parser.add_argument(
        "--testnet",
        action="store_true",
        default=True,
        help="Use testnet (default: True)"
    )
    parser.add_argument(
        "--log-dir",
        default="logs",
        help="Directory for log files (default: logs)"
    )
    
    return parser


def main():
    """
    Main CLI entry point
    """
    # Setup logging
    logger = setup_logging()
    
    try:
        # Parse arguments
        parser = create_parser()
        args = parser.parse_args()
        
        logger.info(f"CLI Arguments: {args}")
        
        # Get API credentials
        print("\nAuthenticating with Binance Futures Testnet...")
        api_key, api_secret = get_api_credentials()
        
        # Initialize client
        client = BinanceFuturesClient(
            api_key=api_key,
            api_secret=api_secret,
            testnet=args.testnet
        )
        
        # Initialize order manager
        order_manager = OrderManager(client)
        
        # Place order
        print("\nProcessing order...")
        order_response = order_manager.create_and_place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )
        
        # Print formatted output
        output = order_manager.format_order_output(order_response)
        print(output)
        
        logger.info("Order processing completed successfully")
        return 0
        
    except ValidationError as e:
        print(f"\n✗ Validation Error: {e}\n", file=sys.stderr)
        logger.error(f"Validation Error: {e}")
        return 1
        
    except ValueError as e:
        print(f"\n✗ Configuration Error: {e}\n", file=sys.stderr)
        logger.error(f"Configuration Error: {e}")
        return 1
        
    except Exception as e:
        print(f"\n✗ Error: {e}\n", file=sys.stderr)
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
