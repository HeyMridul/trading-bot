"""
Example Unit Tests for Validators Module
This demonstrates how to test the trading bot components

To run tests:
    pip install pytest
    pytest tests/
"""

import pytest
from bot.validators import (
    OrderValidator, 
    ValidationError, 
    OrderSide, 
    OrderType
)


class TestSymbolValidation:
    """Test symbol validation"""
    
    def test_valid_symbol(self):
        result = OrderValidator.validate_symbol("BTCUSDT")
        assert result == "BTCUSDT"
    
    def test_lowercase_symbol_converted_to_uppercase(self):
        result = OrderValidator.validate_symbol("btcusdt")
        assert result == "BTCUSDT"
    
    def test_symbol_with_whitespace(self):
        result = OrderValidator.validate_symbol("  ETHUSDT  ")
        assert result == "ETHUSDT"
    
    def test_empty_symbol_raises_error(self):
        with pytest.raises(ValidationError, match="non-empty string"):
            OrderValidator.validate_symbol("")
    
    def test_non_usdt_symbol_raises_error(self):
        with pytest.raises(ValidationError, match="must end with 'USDT'"):
            OrderValidator.validate_symbol("BTCBUSD")
    
    def test_too_short_symbol_raises_error(self):
        with pytest.raises(ValidationError, match="at least 3 characters"):
            OrderValidator.validate_symbol("BT")


class TestSideValidation:
    """Test order side validation"""
    
    def test_valid_buy_side(self):
        result = OrderValidator.validate_side("BUY")
        assert result == OrderSide.BUY
    
    def test_valid_sell_side(self):
        result = OrderValidator.validate_side("SELL")
        assert result == OrderSide.SELL
    
    def test_lowercase_side_accepted(self):
        result = OrderValidator.validate_side("buy")
        assert result == OrderSide.BUY
    
    def test_invalid_side_raises_error(self):
        with pytest.raises(ValidationError, match="Invalid side"):
            OrderValidator.validate_side("INVALID")
    
    def test_empty_side_raises_error(self):
        with pytest.raises(ValidationError, match="non-empty string"):
            OrderValidator.validate_side("")


class TestOrderTypeValidation:
    """Test order type validation"""
    
    def test_valid_market_type(self):
        result = OrderValidator.validate_order_type("MARKET")
        assert result == OrderType.MARKET
    
    def test_valid_limit_type(self):
        result = OrderValidator.validate_order_type("LIMIT")
        assert result == OrderType.LIMIT
    
    def test_valid_stop_limit_type(self):
        result = OrderValidator.validate_order_type("STOP_LIMIT")
        assert result == OrderType.STOP_LIMIT
    
    def test_lowercase_type_accepted(self):
        result = OrderValidator.validate_order_type("market")
        assert result == OrderType.MARKET
    
    def test_invalid_type_raises_error(self):
        with pytest.raises(ValidationError, match="Invalid order type"):
            OrderValidator.validate_order_type("INVALID")


class TestQuantityValidation:
    """Test quantity validation"""
    
    def test_valid_quantity(self):
        result = OrderValidator.validate_quantity(0.001)
        assert result == 0.001
    
    def test_integer_quantity(self):
        result = OrderValidator.validate_quantity(1)
        assert result == 1.0
    
    def test_zero_quantity_raises_error(self):
        with pytest.raises(ValidationError, match="greater than 0"):
            OrderValidator.validate_quantity(0)
    
    def test_negative_quantity_raises_error(self):
        with pytest.raises(ValidationError, match="greater than 0"):
            OrderValidator.validate_quantity(-1)
    
    def test_extremely_large_quantity_raises_error(self):
        with pytest.raises(ValidationError, match="unusually high"):
            OrderValidator.validate_quantity(10_000_000)
    
    def test_invalid_quantity_type_raises_error(self):
        with pytest.raises(ValidationError, match="valid number"):
            OrderValidator.validate_quantity("invalid")


class TestPriceValidation:
    """Test price validation"""
    
    def test_valid_price_for_limit_order(self):
        result = OrderValidator.validate_price(50000.0, OrderType.LIMIT)
        assert result == 50000.0
    
    def test_price_not_required_for_market_order(self):
        result = OrderValidator.validate_price(None, OrderType.MARKET)
        assert result is None
    
    def test_price_rejected_for_market_order(self):
        with pytest.raises(ValidationError, match="should not be specified"):
            OrderValidator.validate_price(50000.0, OrderType.MARKET)
    
    def test_missing_price_for_limit_order_raises_error(self):
        with pytest.raises(ValidationError, match="Price is required"):
            OrderValidator.validate_price(None, OrderType.LIMIT)
    
    def test_zero_price_raises_error(self):
        with pytest.raises(ValidationError, match="greater than 0"):
            OrderValidator.validate_price(0, OrderType.LIMIT)
    
    def test_negative_price_raises_error(self):
        with pytest.raises(ValidationError, match="greater than 0"):
            OrderValidator.validate_price(-100, OrderType.LIMIT)


class TestStopPriceValidation:
    """Test stop price validation"""
    
    def test_valid_stop_price_for_stop_limit(self):
        result = OrderValidator.validate_stop_price(49000.0, OrderType.STOP_LIMIT)
        assert result == 49000.0
    
    def test_stop_price_not_required_for_market_order(self):
        result = OrderValidator.validate_stop_price(None, OrderType.MARKET)
        assert result is None
    
    def test_stop_price_rejected_for_non_stop_orders(self):
        with pytest.raises(ValidationError, match="should only be specified"):
            OrderValidator.validate_stop_price(50000.0, OrderType.MARKET)
    
    def test_missing_stop_price_for_stop_limit_raises_error(self):
        with pytest.raises(ValidationError, match="Stop price is required"):
            OrderValidator.validate_stop_price(None, OrderType.STOP_LIMIT)


class TestCompleteOrderValidation:
    """Test complete order parameter validation"""
    
    def test_valid_market_order_params(self):
        result = OrderValidator.validate_order_params(
            symbol="BTCUSDT",
            side="BUY",
            order_type="MARKET",
            quantity=0.001
        )
        
        assert result['symbol'] == "BTCUSDT"
        assert result['side'] == "BUY"
        assert result['type'] == "MARKET"
        assert result['quantity'] == 0.001
        assert result['price'] is None
    
    def test_valid_limit_order_params(self):
        result = OrderValidator.validate_order_params(
            symbol="ETHUSDT",
            side="SELL",
            order_type="LIMIT",
            quantity=0.01,
            price=2000.0
        )
        
        assert result['symbol'] == "ETHUSDT"
        assert result['side'] == "SELL"
        assert result['type'] == "LIMIT"
        assert result['quantity'] == 0.01
        assert result['price'] == 2000.0
    
    def test_valid_stop_limit_order_params(self):
        result = OrderValidator.validate_order_params(
            symbol="BTCUSDT",
            side="BUY",
            order_type="STOP_LIMIT",
            quantity=0.001,
            price=45000.0,
            stop_price=44000.0
        )
        
        assert result['symbol'] == "BTCUSDT"
        assert result['side'] == "BUY"
        assert result['type'] == "STOP_LIMIT"
        assert result['quantity'] == 0.001
        assert result['price'] == 45000.0
        assert result['stop_price'] == 44000.0


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
