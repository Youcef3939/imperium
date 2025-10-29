import os
import sys
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from core.data.download_yf import download_ohlcv_yf
from core.strategies.momentum import momentum_sma_crossover
from core.strategies.mean_reversion import mean_reversion_rsi2
from core.backtest.engine import run_long_flat_backtest, BacktestConfig
from core.backtest.metrics import summarize

st.set_page_config(page_title="Imperium Quant", layout="wide")

st.title("Imperium Quant,built to backtest trading strategies")

with st.sidebar:
    st.header("Data")
    symbol = st.text_input("Symbol", value="SPY")
    start = st.date_input("Start", value=date(2015, 1, 1))
    end = st.date_input("End", value=date.today())

    st.header("Strategy")
    strat = st.selectbox("Strategy", ["Momentum SMA", "Mean Reversion RSI2"]) 

    if strat == "Momentum SMA":
        fast = st.number_input("Fast SMA", value=50, min_value=2, step=1)
        slow = st.number_input("Slow SMA", value=200, min_value=3, step=1)
        atr_w = st.number_input("ATR Window", value=14, min_value=2, step=1)
        atr_k = st.number_input("ATR K", value=2.0, step=0.1)
    else:
        rsi_w = st.number_input("RSI Window", value=2, min_value=1, step=1)
        rsi_buy = st.number_input("RSI Buy<=", value=10.0, step=1.0)
        rsi_sell = st.number_input("RSI Sell>=", value=70.0, step=1.0)

    st.header("Backtest")
    fees = st.number_input("Fees (bps)", value=1.0, step=0.5)
    slip = st.number_input("Slippage (bps)", value=0.0, step=0.5)
    cash = st.number_input("Initial Cash", value=100000, step=1000)

run = st.button("Run Backtest")

if run:
    with st.spinner("Downloading data and running backtest..."):
        df = download_ohlcv_yf(symbol, start=str(start), end=str(end))
        df.index.name = "date"

        if strat == "Momentum SMA":
            df_sig = momentum_sma_crossover(df, fast=fast, slow=slow, atr_window=atr_w, atr_k=atr_k)
        else:
            df_sig = mean_reversion_rsi2(df, rsi_window=rsi_w, rsi_buy=rsi_buy, rsi_sell=rsi_sell)

        bt = run_long_flat_backtest(
            df_sig,
            cfg=BacktestConfig(fees_bps=fees, slippage_bps=slip, initial_cash=float(cash)),
            run_dir=os.path.join("data", "backtests"),
        )
        res_df = bt["df"]
        metrics = summarize(res_df)

    c1, c2 = st.columns([2, 1])
    with c1:
        fig = px.line(res_df.reset_index(), x="Date" if "Date" in res_df.reset_index().columns else res_df.reset_index().columns[0], y="equity", title="Equity Curve")
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        st.subheader("Metrics")
        st.json({k: round(v, 4) if isinstance(v, float) else v for k, v in metrics.items()})

    st.subheader("Signals Snapshot")
    st.dataframe(res_df[["close", "signal", "position", "strategy_ret", "equity"]].tail(20))
else:
    st.info("Configure parameters in the sidebar and click 'Run Backtest'.")
