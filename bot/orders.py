"""
Order placement logic and orchestration.
"""
from typing import Dict, Any, Optional
import logging
from binance.exceptions import BinanceAPIException, BinanceRequestException

from .client import BinanceFuturesClient
from .validators import OrderValidator, ValidationError


class OrderManager:
    """
    Manages order placement and execution.
    """
    
    def __init__(self, client: BinanceFuturesClient):
        """
        Initialize OrderManager.
        
        Args:
            client: Binance Futures client instance
        """
        self.client = client
        self.validator = OrderValidator()
        self.logger = logging.getLogger(__name__)
    
    def execute_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        Execute a trading order with validation.
        
        Args:
            symbol: Trading pair symbol
            side: Order side (BUY/SELL)
            order_type: Order type (MARKET/LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT)
            
        Returns:
            Dictionary containing order details and execution result
            
        Raises:
            ValidationError: If parameters are invalid
            BinanceAPIException: If API request fails
        """
        # Step 1: Validate all parameters
        self.logger.info("=" * 60)
        self.logger.info("Starting order execution")
        self.logger.info("=" * 60)
        
        try:
            validated_params = self.validator.validate_order_params(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price
            )
            self.logger.info("✓ All parameters validated successfully")
            
        except ValidationError as e:
            self.logger.error(f"✗ Validation failed: {e}")
            raise
        
        # Step 2: Log order request summary
        self._log_order_summary(validated_params)
        
        # Step 3: Verify symbol exists
        try:
            symbol_info = self.client.get_symbol_info(validated_params['symbol'])
            if not symbol_info:
                raise ValidationError(
                    f"Symbol {validated_params['symbol']} is not available on "
                    "Binance Futures Testnet"
                )
            self.logger.info(f"✓ Symbol {validated_params['symbol']} verified")
            
        except BinanceAPIException as e:
            self.logger.error(f"✗ Error verifying symbol: {e}")
            raise
        
        # Step 4: Place the order
        try:
            if validated_params['order_type'] == 'MARKET':
                order_response = self._place_market_order(validated_params)
            else:  # LIMIT
                order_response = self._place_limit_order(validated_params)
            
            # Step 5: Process and return response
            result = self._process_order_response(order_response, validated_params)
            
            self.logger.info("=" * 60)
            self.logger.info("✓ Order execution completed successfully")
            self.logger.info("=" * 60)
            
            return result
            
        except BinanceAPIException as e:
            self.logger.error(f"✗ Binance API error: {e.message}")
            error_result = {
                'success': False,
                'error': f"API Error: {e.message}",
                'error_code': e.code,
                'request': validated_params
            }
            self.logger.info("=" * 60)
            return error_result
            
        except BinanceRequestException as e:
            self.logger.error(f"✗ Network error: {e}")
            error_result = {
                'success': False,
                'error': f"Network error: {str(e)}",
                'request': validated_params
            }
            self.logger.info("=" * 60)
            return error_result
            
        except Exception as e:
            self.logger.error(f"✗ Unexpected error: {e}")
            error_result = {
                'success': False,
                'error': f"Unexpected error: {str(e)}",
                'request': validated_params
            }
            self.logger.info("=" * 60)
            return error_result
    
    def _place_market_order(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Place a MARKET order.
        
        Args:
            params: Validated order parameters
            
        Returns:
            Order response from API
        """
        return self.client.place_market_order(
            symbol=params['symbol'],
            side=params['side'],
            quantity=params['quantity']
        )
    
    def _place_limit_order(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Place a LIMIT order.
        
        Args:
            params: Validated order parameters
            
        Returns:
            Order response from API
        """
        return self.client.place_limit_order(
            symbol=params['symbol'],
            side=params['side'],
            quantity=params['quantity'],
            price=params['price']
        )
    
    def _log_order_summary(self, params: Dict[str, Any]) -> None:
        """
        Log a summary of the order request.
        
        Args:
            params: Validated order parameters
        """
        self.logger.info("Order Request Summary:")
        self.logger.info(f"  Symbol:     {params['symbol']}")
        self.logger.info(f"  Side:       {params['side']}")
        self.logger.info(f"  Type:       {params['order_type']}")
        self.logger.info(f"  Quantity:   {params['quantity']}")
        
        if params['price'] is not None:
            self.logger.info(f"  Price:      {params['price']}")
        
        self.logger.info("-" * 60)
    
    def _process_order_response(
        self,
        response: Dict[str, Any],
        request_params: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Process and structure the order response.
        
        Args:
            response: Raw API response
            request_params: Original request parameters
            
        Returns:
            Structured result dictionary
        """
        # Extract key information
        order_id = response.get('orderId')
        status = response.get('status')
        executed_qty = response.get('executedQty', '0')
        avg_price = response.get('avgPrice', 'N/A')
        
        # Log response details
        self.logger.info("Order Response:")
        self.logger.info(f"  Order ID:      {order_id}")
        self.logger.info(f"  Status:        {status}")
        self.logger.info(f"  Executed Qty:  {executed_qty}")
        self.logger.info(f"  Avg Price:     {avg_price}")
        
        # Structure result
        result = {
            'success': True,
            'order_id': order_id,
            'status': status,
            'executed_qty': executed_qty,
            'avg_price': avg_price,
            'symbol': request_params['symbol'],
            'side': request_params['side'],
            'order_type': request_params['order_type'],
            'quantity': request_params['quantity'],
            'raw_response': response
        }
        
        if request_params['price'] is not None:
            result['price'] = request_params['price']
        
        return result
