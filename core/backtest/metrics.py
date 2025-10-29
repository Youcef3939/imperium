import numpy as np
import pandas as pd


def annualized_return(series: pd.Series, periods_per_year: int = 252) -> float:
    if series.empty:
        return 0.0
    total_return = (1 + series).prod() - 1 # type: ignore
    years = len(series) / periods_per_year
    if years <= 0:
        return 0.0
    return (1 + total_return) ** (1 / years) - 1 # type: ignore


def sharpe_ratio(series: pd.Series, periods_per_year: int = 252, rf: float = 0.0) -> float:
    excess = series - rf / periods_per_year
    denom = excess.std(ddof=0)
    if denom == 0:
        return 0.0
    return (excess.mean() / denom) * np.sqrt(periods_per_year)


def sortino_ratio(series: pd.Series, periods_per_year: int = 252, rf: float = 0.0) -> float:
    excess = series - rf / periods_per_year
    downside = excess.copy()
    downside[downside > 0] = 0
    denom = downside.std(ddof=0)
    if denom == 0:
        return 0.0
    return (excess.mean() / denom) * np.sqrt(periods_per_year)


def max_drawdown(equity: pd.Series) -> float:
    if equity.empty:
        return 0.0
    peak = equity.cummax()
    dd = equity / peak - 1.0
    return dd.min()


def summarize(df: pd.DataFrame) -> dict:
    ret = df["strategy_ret"].fillna(0.0)
    eq = df["equity"].fillna(method="ffill") # type: ignore
    return {
        "CAGR": annualized_return(ret),
        "Sharpe": sharpe_ratio(ret),
        "Sortino": sortino_ratio(ret),
        "MaxDrawdown": float(max_drawdown(eq)),
        "Exposure": float(df["position"].mean()) if "position" in df else 0.0,
        "Turnover": float(df.get("turnover", pd.Series([0])).mean()),
    }