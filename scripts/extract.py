import requests
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("API_KEY")

def fetch_stock_data(symbol):
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}"
    
    response = requests.get(url)
    data = response.json()
    
    # Check if we got valid data
    if "Time Series (Daily)" not in data:
        print(f"Error fetching data for {symbol}: {data}")
        return None
    
    time_series = data["Time Series (Daily)"]
    
    records = []
    for date, values in time_series.items():
        record = {
            "symbol":      symbol,
            "trade_date":  date,
            "open_price":  float(values["1. open"]),
            "high_price":  float(values["2. high"]),
            "low_price":   float(values["3. low"]),
            "close_price": float(values["4. close"]),
            "volume":      int(values["5. volume"])
        }
        records.append(record)
    
    print(f"Fetched {len(records)} records for {symbol}")
    return records


# Test it
if __name__ == "__main__":
    records = fetch_stock_data("AAPL")
    if records:
        print(f"First record: {records[0]}")