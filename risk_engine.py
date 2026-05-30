import pandas as pd
import numpy as np
from scipy.stats import norm
import logging

# Logging Setup
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

class RiskCalculator:
    """
    A professional risk engine to calculate portfolio and asset risk metrics.
    Takes a pandas DataFrame of daily returns as input.
    """

    def __init__(self, returns: pd.DataFrame):
        # Ensure we are working with a DataFrame and create an independent copy
        if isinstance(returns, pd.Series):
            self.returns = returns.to_frame().copy()
        else:
            self.returns = returns.copy()
            
        # Data Sanitization: Handle missing values professionally
        if self.returns.isna().any().any():
            logging.warning("Missing values detected in returns. Dropping NaNs for risk calculations.")
            self.returns = self.returns.dropna()

    def calculate_mdd(self) -> pd.Series:
        """
        Calculates the Maximum Drawdown (MDD) for each asset.
        """
        cumulative_returns = (1 + self.returns).cumprod()
        rolling_max = cumulative_returns.cummax()
        drawdowns = (cumulative_returns - rolling_max) / rolling_max
        
        return drawdowns.min()

    def calculate_historical_var(self, confidence_level: float = 0.95, absolute: bool = False) -> pd.Series:
        """
        Calculates the Historical Value at Risk (VaR).
        """
        var = self.returns.quantile(1 - confidence_level)
        return var.abs() if absolute else var

    def calculate_parametric_var(self, confidence_level: float = 0.95, absolute: bool = False) -> pd.Series:
        r"""
        Calculates the Parametric Value at Risk (VaR) assuming a normal distribution.
        Formula: VaR = \mu + z \cdot \sigma
        """
        mean = self.returns.mean()
        std = self.returns.std()
        
        # Get the z-score for the given confidence level (e.g., -1.645 for 95%)
        z_score = norm.ppf(1 - confidence_level)
        
        var = mean + z_score * std
        return var.abs() if absolute else var

    def calculate_expected_shortfall(self, confidence_level: float = 0.95, absolute: bool = False) -> pd.Series:
        """
        Calculates the Expected Shortfall (ES) / Conditional VaR.
        Represents the average loss in the worst (1 - confidence_level) cases.
        """
        var_thresholds = self.calculate_historical_var(confidence_level, absolute=False)
        
        # Create a boolean mask for returns that are worse than or equal to the VaR threshold
        tail_mask = self.returns <= var_thresholds
        
        # Calculate the mean of these extreme tail events
        es = self.returns[tail_mask].mean()
        return es.abs() if absolute else es


if __name__ == "__main__":
    # Import the data loader we built in Phase 1 to get real data
    # Make sure data_loader.py is in the same directory
    from data_loader import fetch_portfolio_data
    
    test_tickers = ["AAPL", "MSFT", "SPY"]
    
    logging.info("Fetching data to test the Risk Engine...")
    df_returns = fetch_portfolio_data(test_tickers, "2020-01-01", "2024-01-01", "discrete")
    
    if not df_returns.empty:
        # Initialize our OOP Engine
        engine = RiskCalculator(df_returns)
        
        print("\n" + "="*30)
        print("RISK METRICS REPORT")
        print("="*30)
        
        print("\nMaximum Drawdown:")
        print(engine.calculate_mdd().apply(lambda x: f"{x:.2%}"))
        
        print("\nHistorical VaR (95%):")
        print(engine.calculate_historical_var(0.95).apply(lambda x: f"{x:.2%}"))
        
        print("\nParametric VaR (95%):")
        print(engine.calculate_parametric_var(0.95).apply(lambda x: f"{x:.2%}"))
        
        print("\nExpected Shortfall (95%):")
        print(engine.calculate_expected_shortfall(0.95).apply(lambda x: f"{x:.2%}"))