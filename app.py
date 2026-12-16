"""Streamlit dashboard: compare stock performance."""
import pandas as pd
import streamlit as st
import yfinance as yf

from stats import key_figures, rebase

st.set_page_config(page_title="Finance Dashboard", layout="wide")
st.title("Finance Dashboard")

tickers = [t.strip().upper() for t in st.sidebar.text_input("Tickers (comma separated)", "AAPL, MSFT, SAP.DE").split(",") if t.strip()]
start = st.sidebar.date_input("Start date", pd.Timestamp("2022-01-01"))


@st.cache_data(show_spinner=False)
def load(tickers: tuple[str, ...], start) -> pd.DataFrame:
    data = yf.download(list(tickers), start=str(start), auto_adjust=True, progress=False)["Close"]
    return data.to_frame(tickers[0]) if isinstance(data, pd.Series) else data


if tickers:
    prices = load(tuple(tickers), start).ffill().dropna(how="all")
    if prices.empty:
        st.warning("No data found.")
    else:
        st.subheader("Performance (rebased to 100)")
        st.line_chart(rebase(prices))

        stats = key_figures(prices)
        st.subheader("Key figures")
        st.dataframe(stats.style.format("{:.2%}"))
        st.download_button("Download key figures as CSV", stats.to_csv().encode("utf-8"), "key_figures.csv", "text/csv")
st.caption("Educational project. Not investment advice.")
