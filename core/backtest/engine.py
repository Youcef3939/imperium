from __future__ import annotations
import os
import uuid
from dataclasses import dataclass
import pandas as pd


@dataclass
class BacktestConfig:
    fees_bps: float = 1.0
    slippage_bps: float = 0.0
    initial_cash: float = 100_000.0


def run_long_flat_backtest(
    df: pd.DataFrame,
    cfg: BacktestConfig | None = None,
    run_dir: str | None = None,
) -> dict:
    cfg = cfg or BacktestConfig()
    df = df.copy()
    df = df.dropna(subset=["close", "signal"]).copy()
    df["signal"] = df["signal"].astype(float)

    df["position"] = df["signal"].shift(1).fillna(0.0)
    df["ret"] = df["close"].pct_change().fillna(0.0)

    df["turnover"] = (df["position"].diff().abs()).fillna(0.0)
    cost = (cfg.fees_bps + cfg.slippage_bps) / 10_000.0
    df["strategy_ret"] = df["position"] * df["ret"] - df["turnover"] * cost

    eq = (1.0 + df["strategy_ret"]).cumprod() * cfg.initial_cash
    df["equity"] = eq

    run_id = str(uuid.uuid4())
    if run_dir:
        os.makedirs(run_dir, exist_ok=True)
        out_csv = os.path.join(run_dir, f"equity_{run_id}.csv")
        df.to_csv(out_csv, index=True)

    return {
        "run_id": run_id,
        "df": df,
    }