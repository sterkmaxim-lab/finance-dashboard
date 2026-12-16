"""Pure functions for the dashboard (no Streamlit, easy to test)."""
import pandas as pd

TRADING_DAYS = 252


def rebase(prices: pd.DataFrame, base: float = 100.0) -> pd.DataFrame:
    """Scale every column so that the first row equals `base`."""
    return prices / prices.iloc[0] * base


def key_figures(prices: pd.DataFrame) -> pd.DataFrame:
    """Total return, annualized volatility and max drawdown per ticker."""
    rets = prices.pct_change().dropna(how="all")
    return pd.DataFrame(
        {
            "Total return": prices.iloc[-1] / prices.iloc[0] - 1,
            "Annual volatility": rets.std() * (TRADING_DAYS**0.5),
            "Max drawdown": (prices / prices.cummax() - 1).min(),
        }
    )
