# Imperium (MVP)

**intelligent capital. automated growth. enduring legacy**

Imperium is a try for hybrid asset platform that blends quantitative strategies, long‑term portfolio design, and AI‑powered research into one cohesive experience. this MVP is a thin, working slice across all three: quant, wealth, and research—starting with a hands‑on quant backtesting app you can use in minutes

## why this exists

- build wealth with discipline: combine rules‑based strategies with intuitive tools
- learn by doing: run a strategy, see the equity curve, tweak, iterate
- stay ethical and transparent: paper/testnet only; all logic visible

## get this thing going
1. install and run the quant app
   ```bash
   pip install -r requirements.txt
   streamlit run apps/quant_streamlit/app.py
   ```

2. type a symbol like `SPY`, pick a date range

3. choose a strategy:

   - momentum (SMA crossover)
   - mean Reversion (RSI‑2)

4. click run backtest and watch the equity curve and metrics update

you just executed a complete loop: data → signals → backtest → insight

## what’s inside

- quant: simple strategies you can test quickly. plots and metrics that make sense
- wealth: coming next—an easy portfolio builder with rebalancing and an efficient frontier
- research: factor IC/decay and a lightweight model leaderboard to track “what actually works”

## quickstart 
1. use Python 3.10+
2. install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. environment keys (optional for backtests):
   - copy `env.example` to `.env` and add your keys if you plan to use alpaca/alphavantage later
4. create data folders (powershell):
   ```powershell
   mkdir data/raw, data/processed, data/signals, data/backtests, data/models, data/logs, configs
   ```
5. run the quant app:
   ```bash
   streamlit run apps/quant_streamlit/app.py
   ```

## how it's built
- `apps/quant_streamlit/`: the UI: pick a symbol, set parameters, run backtests
- `core/data/`: data downloaders (yfinance now), simple SQLite storage
- `core/strategies/`: indicators (SMA, EMA, RSI, ATR, Bollinger) and two strategies
- `core/backtest/`: vectorized backtester and key metrics (CAGR, Sharpe, Sortino, Max DD)
- `core/execution/`: stubs for alpaca/binance clients and scheduling (paper/testnet next)
- `core/portfolio/`: soon: optimizers and rebalancing
- `core/research/`: soon: factor IC/decay and model leaderboard

## what you can do today

- run equity backtests with real market data (via yfinance)
- compare two strategy archetypes and tweak parameters
- export artifacts to `data/backtests/` for your notebook or deck

## what’s coming next

- paper trading via Alpaca (equities/ETFs)
- binance testnet (crypto) with guardrails
- wealth app: portfolio builder, efficient frontier, rebalance simulator
- research app: factor diagnostics, alpha decay, model leaderboard
- streamlit cloud deployment and a shareable demo

## security & ethics (MVP)

- no real funds. paper/testnet only
- keys live in your local `.env` 
- minimal data collection; logs are local

## troubleshooting

- install issues on windows? try creating a fresh venv and updating `pip`
- missing TA indicators? ensure `ta` is installed (it’s in `requirements.txt`)
- empty chart? check your date range and symbol, or try a major ETF (e.g., `SPY`)

## license & contribution
this MVP is designed to be practical and educational. PRs and issue reports are welcome—especially around additional strategies, metrics, and UI improvements

---
If you read this far, you’re the kind of builder Imperium is for: curious, disciplined, and long‑term oriented. fire up the app, kick the tires, and let the data speak!