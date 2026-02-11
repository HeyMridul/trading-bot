"""
Binance Futures API client wrapper.
"""
import os
from typing import Dict, Any, Optional
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
import logging


class BinanceFuturesClient:
    """
    Wrapper for Binance Futures API interactions.
    """
    
    TESTNET_URL = "https://testnet.binancefuture.com"
    
    def __init__(self, api_key: Optional[str] = None, api_secret: Optional[str] = None):
        """
        Initialize Binance Futures client.
        
        Args:
            api_key: Binance API key (reads from env if not provided)
            api_secret: Binance API secret (reads from env if not provided)
            
        Raises:
            ValueError: If API credentials are missing
        """
        self.api_key = api_key or os.getenv('BINANCE_API_KEY')
        self.api_secret = api_secret or os.getenv('BINANCE_API_SECRET')
        
        if not self.api_key or not self.api_secret:
            raise ValueError(
                "API credentials not found. Please set BINANCE_API_KEY and "
                "BINANCE_API_SECRET environment variables."
            )
        
        # Initialize client with testnet URL
        self.client = Client(
            self.api_key,
            self.api_secret,
            testnet=True
        )
        
        # Set Futures testnet URL
        self.client.FUTURES_URL = self.TESTNET_URL
        
        self.logger = logging.getLogger(__name__)
        self.logger.info("Binance Futures client initialized for TESTNET")
    
    def test_connection(self) -> bool:
        """
        Test connection to Binance Futures API.
        
        Returns:
            True if connection successful
            
        Raises:
            Exception: If connection fails
        """
        try:
            self.client.futures_ping()
            self.logger.info("Successfully connected to Binance Futures Testnet")
            return True
        except Exception as e:
            self.logger.error(f"Connection test failed: {e}")
            raise
    
    def get_account_info(self) -> Dict[str, Any]:
        """
        Get Futures account information.
        
        Returns:
            Account information dictionary
        """
        try:
            account_info = self.client.futures_account()
            self.logger.debug(f"Account info retrieved: {account_info}")
            return account_info
        except BinanceAPIException as e:
            self.logger.error(f"API error getting account info: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Unexpected error getting account info: {e}")
            raise
    
    def get_symbol_info(self, symbol: str) -> Optional[Dict[str, Any]]:
        """
        Get information about a specific trading symbol.
        
        Args:
            symbol: Trading pair symbol
            
        Returns:
            Symbol information or None if not found
        """
        try:
            exchange_info = self.client.futures_exchange_info()
            
            for s in exchange_info['symbols']:
                if s['symbol'] == symbol:
                    return s
            
            self.logger.warning(f"Symbol {symbol} not found")
            return None
            
        except BinanceAPIException as e:
            self.logger.error(f"API error getting symbol info: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Unexpected error getting symbol info: {e}")
            raise
    
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ) -> Dict[str, Any]:
        """
        Place a MARKET order on Binance Futures.
        
        Args:
            symbol: Trading pair symbol (e.g., BTCUSDT)
            side: Order side (BUY or SELL)
            quantity: Order quantity
            
        Returns:
            Order response from Binance API
            
        Raises:
            BinanceAPIException: If API request fails
        """
        try:
            self.logger.info(
                f"Placing MARKET order: {side} {quantity} {symbol}"
            )
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
            
            self.logger.info(
                f"MARKET order placed successfully. Order ID: {order.get('orderId')}"
            )
            self.logger.debug(f"Order response: {order}")
            
            return order
            
        except BinanceAPIException as e:
            self.logger.error(
                f"Binance API error placing MARKET order: {e.message} "
                f"(Code: {e.code})"
            )
            raise
        except BinanceRequestException as e:
            self.logger.error(f"Binance request error: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Unexpected error placing MARKET order: {e}")
            raise
    
    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        time_in_force: str = 'GTC'
    ) -> Dict[str, Any]:
        """
        Place a LIMIT order on Binance Futures.
        
        Args:
            symbol: Trading pair symbol (e.g., BTCUSDT)
            side: Order side (BUY or SELL)
            quantity: Order quantity
            price: Limit price
            time_in_force: Time in force (default: GTC - Good Till Cancel)
            
        Returns:
            Order response from Binance API
            
        Raises:
            BinanceAPIException: If API request fails
        """
        try:
            self.logger.info(
                f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}"
            )
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                timeInForce=time_in_force,
                quantity=quantity,
                price=price
            )
            
            self.logger.info(
                f"LIMIT order placed successfully. Order ID: {order.get('orderId')}"
            )
            self.logger.debug(f"Order response: {order}")
            
            return order
            
        except BinanceAPIException as e:
            self.logger.error(
                f"Binance API error placing LIMIT order: {e.message} "
                f"(Code: {e.code})"
            )
            raise
        except BinanceRequestException as e:
            self.logger.error(f"Binance request error: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Unexpected error placing LIMIT order: {e}")
            raise
    
    def get_order_status(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Get status of a specific order.
        
        Args:
            symbol: Trading pair symbol
            order_id: Order ID
            
        Returns:
            Order status information
        """
        try:
            order = self.client.futures_get_order(
                symbol=symbol,
                orderId=order_id
            )
            self.logger.debug(f"Order status: {order}")
            return order
            
        except BinanceAPIException as e:
            self.logger.error(f"API error getting order status: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Unexpected error getting order status: {e}")
            raise
