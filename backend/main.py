from fastapi import FastAPI
from .db import init_db, get_all_trades, save_trade
from .coindcx_api import get_positions, get_closed_trades

app = FastAPI(title="CoinDCX Futures Tracker - Backend")

@app.on_event("startup")
def startup_event():
    init_db()

@app.get("/positions")
def positions():
    # returns live positions from CoinDCX (proxy)
    return get_positions()

@app.get("/closed_trades")
def closed_trades():
    # returns recent closed trades from CoinDCX (proxy)
    return get_closed_trades()

@app.get("/trades")
def trades():
    # trades saved in local DB (empty on first run)
    return get_all_trades()
