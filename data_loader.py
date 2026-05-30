import yfinance as yf
import pandas as pd
import numpy as np
import logging
from typing import Union, List

# Logging Setup
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def fetch_portfolio_data(tickers: Union[str, List[str]], start_date: str, end_date: str, return_type: str = "discrete") -> pd.DataFrame:
    """
    Fetches historical stock data and calculates returns for single or multiple tickers.
    """
    logging.info(f"Fetching data for: {tickers}")
    
    try:
        data = yf.download(tickers, start=start_date, end=end_date, auto_adjust=True)
        
        if data.empty:
            logging.warning("Downloaded data is empty. Check your tickers and dates.")
            return pd.DataFrame()

        # Handle formatting differences between single and multiple tickers in yfinance
        if isinstance(tickers, str) or len(tickers) == 1:
            close_prices = pd.DataFrame(data["Close"])
            if isinstance(tickers, list):
                close_prices.columns = tickers
            else:
                close_prices.columns = [tickers]
        else:
            close_prices = data["Close"]

        # Calculate returns
        if return_type == "log":
            returns = np.log(close_prices / close_prices.shift(1)).dropna()
        else:
            returns = close_prices.pct_change().dropna()
            
        return returns

    except Exception as e:
        logging.error(f"Error fetching data: {e}")
        return pd.DataFrame()

if __name__ == "__main__":
    # Test with multiple tickers for a realistic portfolio scenario
    portfolio_tickers = ["AAPL", "MSFT", "JPM", "SPY"]
    
    returns_df = fetch_portfolio_data(
        tickers=portfolio_tickers, 
        start_date="2020-01-01", 
        end_date="2024-01-01", 
        return_type="discrete"
    )
    
    print("\nPortfolio Returns (first 5 days):")
    print(returns_df.head())