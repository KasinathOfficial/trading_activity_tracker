import sqlite3
import os

DB_NAME = os.getenv('TRADES_DB', 'trades.db')

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS trades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        symbol TEXT,
        side TEXT,
        leverage INTEGER,
        qty REAL,
        entry_price REAL,
        exit_price REAL,
        entry_ts TEXT,
        exit_ts TEXT,
        pnl REAL,
        fees REAL,
        liquidation_price REAL,
        raw_json TEXT
    )
    """)
    conn.commit()
    conn.close()

def save_trade(trade: dict):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO trades (symbol, side, leverage, qty, entry_price, exit_price, entry_ts, exit_ts, pnl, fees, liquidation_price, raw_json)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        trade.get('symbol'),
        trade.get('side'),
        trade.get('leverage'),
        trade.get('qty'),
        trade.get('entry_price'),
        trade.get('exit_price'),
        trade.get('entry_ts'),
        trade.get('exit_ts'),
        trade.get('pnl'),
        trade.get('fees'),
        trade.get('liquidation_price'),
        str(trade)
    ))
    conn.commit()
    conn.close()

def get_all_trades():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM trades ORDER BY id DESC LIMIT 500")
    rows = cursor.fetchall()
    cols = [d[0] for d in cursor.description]
    conn.close()
    return [dict(zip(cols, r)) for r in rows]
