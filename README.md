# Systematic Risk & Stress-Testing Dashboard

## 📌 Overview
A modular, OOP-based risk management dashboard built with Python. It fetches live market data and calculates standard institutional risk metrics to assess portfolio tail risks and historical drawdowns.

## 🚀 Key Features
- **Data Engineering:** Automated data extraction via "yfinance" with robust handling of missing values and caching.
- **Risk Engine (OOP):** Object-oriented calculator for Maximum Drawdown (MDD), Historical VaR (95%), Parametric VaR, and Expected Shortfall (CVaR).
- **Interactive UI:** Real-time web dashboard built with "streamlit" and "plotly" for dynamic, institutional-grade visualizations.
- **Quality Assurance:** Mathematical validation of risk logic using "pytest".

## 🛠️ Tech Stack
- **Language:** Python
- **Data & Math:** "pandas", "numpy", "scipy", "yfinance"
- **Frontend:** "streamlit", "plotly"
- **Testing:** "pytest"

## 💻 How to Run Locally

1. Clone the repository:
```bash
git clone [https://github.com/Jan-Proj/Systematic-Risk-Dashboard.git](https://github.com/Jan-Proj/Systematic-Risk-Dashboard.git)
```

2. Activate a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install the required packages:
```bash
pip install pandas numpy scipy yfinance streamlit plotly pytest
```

4. Launch the dashboard:
```bash
streamlit run app.py
```

## ⚠️ Disclaimer
This project is for educational and portfolio demonstration purposes only. It does not constitute financial advice.
