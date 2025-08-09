import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()
BACKEND = os.getenv('BACKEND_URL', 'http://127.0.0.1:8000')

st.set_page_config(page_title='CoinDCX Futures Tracker', layout='wide')
st.title('📊 CoinDCX Futures Trading Tracker - MVP')

st.sidebar.header('Connection')
st.sidebar.write('Make sure backend is running (uvicorn backend.main:app)')

if st.sidebar.button('Refresh'):
    st.experimental_rerun()

col1, col2 = st.columns(2)

with col1:
    st.subheader('Live Positions')
    try:
        res = requests.get(f"{BACKEND}/positions", timeout=8).json()
    except Exception as e:
        res = {'error': str(e)}
    st.write(res)

with col2:
    st.subheader('Closed Trades (Exchange)')
    try:
        res2 = requests.get(f"{BACKEND}/closed_trades", timeout=8).json()
    except Exception as e:
        res2 = {'error': str(e)}
    st.write(res2)

st.markdown('---')
st.subheader('Local Saved Trades')
try:
    local = requests.get(f"{BACKEND}/trades", timeout=8).json()
except Exception as e:
    local = {'error': str(e)}
st.write(local)

st.info('This is a skeleton repo. Next: automatic logging + review engine + Telegram alerts can be added.')
