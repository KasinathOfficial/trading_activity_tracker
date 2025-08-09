# CoinDCX Futures Trading Tracker (Streamlit + FastAPI)

Minimal MVP to track CoinDCX futures positions and closed trades, store them locally,
and display them in a Streamlit dashboard. Designed to be extended with journaling,
automated post-trade reviews, and Telegram alerts.

## Contents
- `backend/` - FastAPI backend, DB helpers, CoinDCX API client (skeleton)
- `frontend/` - Streamlit UI
- `requirements.txt` - Python dependencies
- `.env.example` - env vars example

## Quickstart (local)
1. Clone or extract repository.
2. Create a Python venv and install deps:
   ```bash
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your COINDCX_API_KEY and COINDCX_API_SECRET
4. Start FastAPI backend:
   ```bash
   cd backend
   uvicorn main:app --reload --port 8000
   ```
5. Start Streamlit frontend (in a separate terminal):
   ```bash
   cd frontend
   streamlit run app.py
   ```

## Next steps I can add for you
- Automatic logging of closed futures trades into SQLite
- Post-trade review engine (scoring + suggestions)
- Telegram notifications and daily summaries
- Dockerfile and deployment guide
