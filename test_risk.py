import pandas as pd
import pytest
from risk_engine import RiskCalculator

def test_maximum_drawdown():
    """
    Tests if the Maximum Drawdown is calculated correctly using a deterministic scenario.
    Prices simulated: 100 -> 120 (+20%) -> 60 (-50%) -> 90 (+50%)
    The MDD must be exactly -50%.
    """
    # 1. SETUP: Create fake return data where we know the exact mathematical outcome
    mock_returns = pd.DataFrame({"Test_Asset": [0.20, -0.50, 0.50]})
    
    # 2. EXECUTION: Pass the fake data to our engine
    engine = RiskCalculator(mock_returns)
    mdd = engine.calculate_mdd()
    
    # 3. ASSERTION: Check if the engine's result matches the mathematical truth
    # We use pytest.approx() to avoid floating-point precision errors (like -0.50000000001)
    assert mdd["Test_Asset"] == pytest.approx(-0.50)

def test_historical_var_absolute_flag():
    """
    Tests if the 'absolute=True' flag in our VaR calculation works correctly.
    """
    mock_returns = pd.DataFrame({"Test_Asset": [-0.01, -0.05, 0.02, 0.03]})
    engine = RiskCalculator(mock_returns)
    
    # Calculate VaR normally (should be negative) and absolute (should be positive)
    # Using 95% confidence level to ensure we are looking at the negative tail
    var_normal = engine.calculate_historical_var(confidence_level=0.95, absolute=False)
    var_absolute = engine.calculate_historical_var(confidence_level=0.95, absolute=True)
    
    assert var_normal["Test_Asset"] < 0
    assert var_absolute["Test_Asset"] > 0