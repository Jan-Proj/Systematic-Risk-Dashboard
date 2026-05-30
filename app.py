import streamlit as st
import plotly.express as px
import pandas as pd
import datetime
from data_loader import fetch_portfolio_data
from risk_engine import RiskCalculator

# --- 1. Caching Data Loader ---
@st.cache_data(show_spinner=False)
def get_cached_data(tickers, start_date, end_date):
    """
    Wraps the data loader in a Streamlit cache to prevent redownloading 
    data every time a UI widget (like a slider) is changed.
    """
    return fetch_portfolio_data(tickers, start_date, end_date, "discrete")

def main():
    # --- 2. Page Configuration ---
    st.set_page_config(page_title="Risk Dashboard", layout="wide")
    st.title("Systematic Risk & Stress-Testing Dashboard")

    # --- 3. Sidebar Inputs (User Interface) ---
    st.sidebar.header("Portfolio Settings")
    tickers_input = st.sidebar.text_input("Tickers (comma-separated)", "AAPL, MSFT, SPY")
    start_date = st.sidebar.date_input("Start Date", datetime.date(2020, 1, 1))
    end_date = st.sidebar.date_input("End Date", datetime.date.today())
    conf_level = st.sidebar.slider("Confidence Level", 0.90, 0.99, 0.95, 0.01)

    # --- 4. Execution Logic ---
    if st.sidebar.button("Analyze Portfolio"):
        # Clean the ticker strings
        tickers = [t.strip() for t in tickers_input.split(",")]

        with st.spinner("Fetching market data..."):
            # Call our cached wrapper instead of the raw function
            returns_df = get_cached_data(
                tickers,
                start_date.strftime("%Y-%m-%d"),
                end_date.strftime("%Y-%m-%d")
            )

        if returns_df.empty:
            st.error("Failed to fetch data. Check your tickers and dates.")
        else:
            # --- 5. Calculate Metrics ---
            engine = RiskCalculator(returns_df)

            mdd = engine.calculate_mdd()
            var = engine.calculate_historical_var(conf_level, absolute=True)
            es = engine.calculate_expected_shortfall(conf_level, absolute=True)

            # --- 6. Display Metrics ---
            st.subheader("Key Risk Metrics")
            metrics_df = pd.DataFrame({
                "Maximum Drawdown": mdd,
                f"Historical VaR ({conf_level*100:.0f}%)": var,
                f"Expected Shortfall ({conf_level*100:.0f}%)": es
            })

            st.dataframe(metrics_df.style.format("{:.2%}"), use_container_width=True)

            # --- 7. Plot Cumulative Performance ---
            st.subheader("Cumulative Performance")
            cum_returns = (1 + returns_df).cumprod()

            fig = px.line(
                cum_returns,
                x=cum_returns.index,
                y=cum_returns.columns,
                labels={"value": "Cumulative Return", "Date": "Date"}
            )
            
            # Make the plot look more like a pro trading terminal
            fig.update_layout(
                template="plotly_dark", 
                hovermode="x unified",
                legend_title_text="Assets"
            )
            st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()