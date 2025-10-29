import pandas as pd
from .features import add_rsi, add_bbands


def mean_reversion_rsi2(
    df: pd.DataFrame,
    rsi_window: int = 2,
    rsi_buy: float = 10.0,
    rsi_sell: float = 70.0,
) -> pd.DataFrame:
    df = df.copy()
    df = add_rsi(df, rsi_window)
    df["signal"] = 0
    df.loc[df[f"rsi_{rsi_window}"] <= rsi_buy, "signal"] = 1
    df.loc[df[f"rsi_{rsi_window}"] >= rsi_sell, "signal"] = 0
    return df


def mean_reversion_bbands(
    df: pd.DataFrame,
    window: int = 20,
    n_stdev: float = 2.0,
) -> pd.DataFrame:
    df = df.copy()
    df = add_bbands(df, window=window, n_stdev=n_stdev)
    df["signal"] = 0
    df.loc[df["close"] < df[f"bb_dn_{window}"], "signal"] = 1
    df.loc[df["close"] > df[f"bb_up_{window}"], "signal"] = 0
    return df