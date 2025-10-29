import pandas as pd
from ta.trend import EMAIndicator, SMAIndicator
from ta.momentum import RSIIndicator
from ta.volatility import AverageTrueRange, BollingerBands


def add_sma(df: pd.DataFrame, window: int, price_col: str = "close") -> pd.DataFrame:
	name = f"sma_{window}"
	df[name] = SMAIndicator(close=df[price_col], window=window, fillna=False).sma_indicator()
	return df


def add_ema(df: pd.DataFrame, window: int, price_col: str = "close") -> pd.DataFrame:
	name = f"ema_{window}"
	df[name] = EMAIndicator(close=df[price_col], window=window, fillna=False).ema_indicator()
	return df


def add_rsi(df: pd.DataFrame, window: int = 14, price_col: str = "close") -> pd.DataFrame:
	name = f"rsi_{window}"
	df[name] = RSIIndicator(close=df[price_col], window=window, fillna=False).rsi()
	return df


def add_atr(df: pd.DataFrame, window: int = 14) -> pd.DataFrame:
	name = f"atr_{window}"
	df[name] = AverageTrueRange(high=df["high"], low=df["low"], close=df["close"], window=window).average_true_range()
	return df


def add_bbands(df: pd.DataFrame, window: int = 20, n_stdev: float = 2.0, price_col: str = "close") -> pd.DataFrame:
	bb = BollingerBands(close=df[price_col], window=window, window_dev=n_stdev) # type: ignore
	df[f"bb_mid_{window}"] = bb.bollinger_mavg()
	df[f"bb_up_{window}"] = bb.bollinger_hband()
	df[f"bb_dn_{window}"] = bb.bollinger_lband()
	return df