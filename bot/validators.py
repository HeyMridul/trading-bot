"""
Input validation utilities for trading bot.
"""
from typing import Optional


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


class OrderValidator:
    """Validates trading order parameters."""
    
    VALID_SIDES = ['BUY', 'SELL']
    VALID_ORDER_TYPES = ['MARKET', 'LIMIT']
    
    @staticmethod
    def validate_symbol(symbol: str) -> str:
        """
        Validate trading symbol.
        
        Args:
            symbol: Trading pair symbol (e.g., BTCUSDT)
            
        Returns:
            Uppercased symbol
            
        Raises:
            ValidationError: If symbol is invalid
        """
        if not symbol or not isinstance(symbol, str):
            raise ValidationError("Symbol must be a non-empty string")
        
        symbol = symbol.upper().strip()
        
        if len(symbol) < 6:
            raise ValidationError(
                f"Invalid symbol '{symbol}'. Must be at least 6 characters "
                "(e.g., BTCUSDT)"
            )
        
        return symbol
    
    @staticmethod
    def validate_side(side: str) -> str:
        """
        Validate order side (BUY/SELL).
        
        Args:
            side: Order side
            
        Returns:
            Uppercased side
            
        Raises:
            ValidationError: If side is invalid
        """
        if not side or not isinstance(side, str):
            raise ValidationError("Side must be a non-empty string")
        
        side = side.upper().strip()
        
        if side not in OrderValidator.VALID_SIDES:
            raise ValidationError(
                f"Invalid side '{side}'. Must be one of: "
                f"{', '.join(OrderValidator.VALID_SIDES)}"
            )
        
        return side
    
    @staticmethod
    def validate_order_type(order_type: str) -> str:
        """
        Validate order type (MARKET/LIMIT).
        
        Args:
            order_type: Type of order
            
        Returns:
            Uppercased order type
            
        Raises:
            ValidationError: If order type is invalid
        """
        if not order_type or not isinstance(order_type, str):
            raise ValidationError("Order type must be a non-empty string")
        
        order_type = order_type.upper().strip()
        
        if order_type not in OrderValidator.VALID_ORDER_TYPES:
            raise ValidationError(
                f"Invalid order type '{order_type}'. Must be one of: "
                f"{', '.join(OrderValidator.VALID_ORDER_TYPES)}"
            )
        
        return order_type
    
    @staticmethod
    def validate_quantity(quantity: float) -> float:
        """
        Validate order quantity.
        
        Args:
            quantity: Order quantity
            
        Returns:
            Validated quantity
            
        Raises:
            ValidationError: If quantity is invalid
        """
        try:
            quantity = float(quantity)
        except (ValueError, TypeError):
            raise ValidationError("Quantity must be a valid number")
        
        if quantity <= 0:
            raise ValidationError(
                f"Quantity must be greater than 0, got {quantity}"
            )
        
        return quantity
    
    @staticmethod
    def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
        """
        Validate order price.
        
        Args:
            price: Order price
            order_type: Type of order
            
        Returns:
            Validated price or None for MARKET orders
            
        Raises:
            ValidationError: If price is invalid
        """
        if order_type == 'MARKET':
            if price is not None:
                raise ValidationError(
                    "Price should not be specified for MARKET orders"
                )
            return None
        
        # For LIMIT orders, price is required
        if order_type == 'LIMIT':
            if price is None:
                raise ValidationError(
                    "Price is required for LIMIT orders"
                )
            
            try:
                price = float(price)
            except (ValueError, TypeError):
                raise ValidationError("Price must be a valid number")
            
            if price <= 0:
                raise ValidationError(
                    f"Price must be greater than 0, got {price}"
                )
        
        return price
    
    @classmethod
    def validate_order_params(
        cls,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None
    ) -> dict:
        """
        Validate all order parameters.
        
        Args:
            symbol: Trading pair symbol
            side: Order side (BUY/SELL)
            order_type: Order type (MARKET/LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT)
            
        Returns:
            Dictionary of validated parameters
            
        Raises:
            ValidationError: If any parameter is invalid
        """
        validated = {
            'symbol': cls.validate_symbol(symbol),
            'side': cls.validate_side(side),
            'order_type': cls.validate_order_type(order_type),
            'quantity': cls.validate_quantity(quantity),
            'price': cls.validate_price(price, order_type.upper())
        }
        
        return validated
