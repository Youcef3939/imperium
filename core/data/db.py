import os
import sqlite3
from typing import Iterable, Tuple

DB_DEFAULT_URL = os.environ.get("SQLITE_URL", "sqlite:///data/imperium.db")


def _resolve_sqlite_path(url: str) -> str:
    if url.startswith("sqlite:///"):
        return url.replace("sqlite:///", "")
    return url


def get_connection(url: str | None = None) -> sqlite3.Connection:
    path = _resolve_sqlite_path(url or DB_DEFAULT_URL)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    return conn


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS prices (
            symbol TEXT NOT NULL,
            date TEXT NOT NULL,
            open REAL,
            high REAL,
            low REAL,
            close REAL,
            adj_close REAL,
            volume REAL,
            PRIMARY KEY (symbol, date)
        );
        """
    )
    conn.commit()


def upsert_prices(conn: sqlite3.Connection, rows: Iterable[Tuple]) -> None:
    conn.executemany(
        """
        INSERT INTO prices (symbol, date, open, high, low, close, adj_close, volume)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(symbol, date) DO UPDATE SET
            open=excluded.open,
            high=excluded.high,
            low=excluded.low,
            close=excluded.close,
            adj_close=excluded.adj_close,
            volume=excluded.volume
        """,
        rows,
    )
    conn.commit()