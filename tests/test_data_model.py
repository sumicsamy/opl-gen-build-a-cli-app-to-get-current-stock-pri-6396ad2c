import pytest
from src.data_model import StockPrice

@pytest.fixture
def stock_price():
    return StockPrice('AAPL', 150.25, '2024-01-01')

def test_stock_price(stock_price):
    assert stock_price.symbol == 'AAPL'
    assert stock_price.price == 150.25