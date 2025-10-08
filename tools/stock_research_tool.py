import yfinance as yf
from crewai.tools import tool

@tool("Stock infomation Tool")
def get_stock_price(stock_symbol: str) -> str:
    """
    Fetches the current stock price and other relevant information for the given stock symbol using yfinance.

    Parameters:
        stock_symbol (str): The stock symbol to look up (e.g., "AAPL" for Apple Inc.).

    Returns:
        str: A message with the current stock price, daily change, and other relevant information.
    """
    stock = yf.Ticker(stock_symbol)
    info = stock.info
    current_price = info.get("regularMarketPrice")
    change = info.get("regularMarketChange")
    percent_change = info.get("regularMarketChangePercent")
    currency = info.get("currency", "USD")

    if current_price is None:
        return f"Could not retrieve data for stock symbol: {stock_symbol}. Please check the symbol and try again."
    return(
        f"The current price of {stock_symbol} is {current_price} {currency}. "
        f"It has changed by {change} ({percent_change:.2f}%) today."
    )

