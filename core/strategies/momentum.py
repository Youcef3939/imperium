import pandas as pd
from .features import add_sma, add_atr


def momentum_sma_crossover(
    df: pd.DataFrame,
    fast: int = 50,
    slow: int = 200,
    atr_window: int = 14,
    atr_k: float = 2.0,
) -> pd.DataFrame:
    df = df.copy()
    df = add_sma(df, fast)
    df = add_sma(df, slow)
    df = add_atr(df, atr_window)
    df["signal"] = (df[f"sma_{fast}"] > df[f"sma_{slow}"]).astype(int)
    df["atr_stop"] = df["close"] - atr_k * df[f"atr_{atr_window}"]
    return df
