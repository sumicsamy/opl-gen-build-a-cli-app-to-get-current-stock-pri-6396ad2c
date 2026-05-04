class StockPrice:
    def __init__(self, symbol: str, price: float, change_percent: float, timestamp: str):
        self.symbol = symbol
        self.price = price
        self.change_percent = change_percent
        self.timestamp = timestamp

    def to_dict(self):
        return {
            'symbol': self.symbol,
            'price': self.price,
            'change_percent': self.change_percent,
            'timestamp': self.timestamp
        }


class HistoricalPriceData:
    def __init__(self, symbol: str, date: str, prices: list[StockPrice]):
        self.symbol = symbol
        self.date = date
        self.prices = prices

    def to_dict(self):
        return {
            'symbol': self.symbol,
            'date': self.date,
            'prices': [p.to_dict() for p in self.prices]
        }


class StockData:
    def __init__(self, symbol: str, price: float, change_percent: float, market_cap: float):
        self.symbol = symbol
        self.price = price
        self.change_percent = change_percent
        self.market_cap = market_cap

    def to_dict(self):
        return {
            'symbol': self.symbol,
            'price': self.price,
            'change_percent': self.change_percent,
            'market_cap': self.market_cap
        }
