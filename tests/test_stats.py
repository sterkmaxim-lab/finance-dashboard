import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from stats import key_figures, rebase  # noqa: E402


def prices() -> pd.DataFrame:
    idx = pd.bdate_range("2024-01-01", periods=4)
    return pd.DataFrame({"AAA": [10.0, 12.0, 6.0, 15.0], "BBB": [20.0, 20.0, 20.0, 20.0]}, index=idx)


def test_rebase_starts_at_base():
    out = rebase(prices())
    assert out.iloc[0].tolist() == [100.0, 100.0]
    assert out["AAA"].iloc[-1] == pytest.approx(150.0)


def test_key_figures():
    out = key_figures(prices())
    assert out.loc["AAA", "Total return"] == pytest.approx(0.5)
    assert out.loc["AAA", "Max drawdown"] == pytest.approx(-0.5)
    assert out.loc["BBB", "Annual volatility"] == pytest.approx(0.0)
    assert out.loc["BBB", "Max drawdown"] == pytest.approx(0.0)
