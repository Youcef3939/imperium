import os
from typing import Optional
import pandas as pd
import yfinance as yf
from .db import get_connection, init_db, upsert_prices

RAW_DIR = "data/raw"


def download_ohlcv_yf(symbol: str, start: Optional[str] = None, end: Optional[str] = None) -> pd.DataFrame:
	ticker = yf.Ticker(symbol)
	df = ticker.history(start=start, end=end, auto_adjust=False)
	if df.empty:
		raise ValueError(f"No data for {symbol}")
	df = df.rename(columns={
		"Open": "open",
		"High": "high",
		"Low": "low",
		"Close": "close",
		"Volume": "volume",
		"Adj Close": "adj_close",
	})
	df.index = pd.to_datetime(df.index)
	df["symbol"] = symbol
	return df[["symbol", "open", "high", "low", "close", "adj_close", "volume"]]


def save_csv(df: pd.DataFrame, symbol: str) -> str:
	os.makedirs(RAW_DIR, exist_ok=True)
	path = os.path.join(RAW_DIR, f"{symbol}.csv")
	df_to_save = df.copy()
	df_to_save.insert(1, "date", df_to_save.index.strftime("%Y-%m-%d")) # type: ignore
	df_to_save.to_csv(path, index=False)
	return path


def save_sqlite(df: pd.DataFrame) -> None:
	conn = get_connection()
	init_db(conn)
	df_to_upsert = df.copy()
	df_to_upsert.insert(1, "date", df_to_upsert.index.strftime("%Y-%m-%d")) # type: ignore
	rows = list(
		zip(
			df_to_upsert["symbol"].astype(str),
			df_to_upsert["date"].astype(str),
			df_to_upsert["open"].astype(float),
			df_to_upsert["high"].astype(float),
			df_to_upsert["low"].astype(float),
			df_to_upsert["close"].astype(float),
			df_to_upsert.get("adj_close", df_to_upsert["close"]).astype(float),
			df_to_upsert["volume"].astype(float),
		)
	)
	upsert_prices(conn, rows)