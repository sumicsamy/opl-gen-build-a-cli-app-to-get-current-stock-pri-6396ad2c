import requests
import os
import json
from typing import Dict, Optional


class APIClient:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("API_KEY")

    def get_current_price(self, symbol: str) -> Dict:
        endpoint = f"query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={self.api_key}"
        response = requests.get(f"https://www.alphavantage.co/{endpoint}")
        if response.status_code == 200:
            data = response.json()
            return data.get("Time Series (Daily)", {})
        return {"error": "Failed to fetch stock data"}

    def get_historical_data(self, symbol: str, start_date: str, end_date: str) -> Dict:
        endpoint = f"query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={self.api_key}"
        response = requests.get(f"https://www.alphavantage.co/{endpoint}")
        if response.status_code == 200:
            data = response.json()
            filtered_data = {date: price for date, price in data["Time Series (Daily)"].items() 
                              if start_date <= date <= end_date}
            return filtered_data
        return {"error": "Failed to fetch historical stock data"}
