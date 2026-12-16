# finance-dashboard

![finance-dashboard](docs/banner.png)

[![CI](https://github.com/sterkmaxim-lab/finance-dashboard/actions/workflows/ci.yml/badge.svg)](https://github.com/sterkmaxim-lab/finance-dashboard/actions/workflows/ci.yml)

Interactive Streamlit dashboard to compare the performance of stocks.

## Features
- Enter any tickers (e.g. `AAPL, MSFT, SAP.DE`)
- Rebased performance chart
- Total return, annual volatility and maximum drawdown per ticker
- CSV download of the key figures

## Structure
- `app.py`: Streamlit user interface
- `stats.py`: pure calculation functions (`rebase`, `key_figures`), covered by tests in `tests/`

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Development
```bash
pip install pytest
pytest
```

## Stack
Python, Streamlit, pandas, yfinance, pytest

> Educational project. Not investment advice.
