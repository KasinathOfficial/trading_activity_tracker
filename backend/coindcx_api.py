"""Minimal CoinDCX client skeleton.
NOTE: This is a simple REST wrapper that expects API key/secret in env vars.
The exact signing method may differ; consult CoinDCX docs and adjust _sign_payload.
"""

import os, time, hmac, hashlib, json, requests

BASE_URL = os.getenv('COINDCX_BASE', 'https://api.coindcx.com')
API_KEY = os.getenv('COINDCX_API_KEY')
API_SECRET = os.getenv('COINDCX_API_SECRET')

def _sign_payload(payload: dict) -> str:
    # CoinDCX uses HMAC-SHA256 of JSON payload or query string depending on endpoint.
    msg = json.dumps(payload, separators=(',', ':'), sort_keys=True)
    return hmac.new(API_SECRET.encode(), msg.encode(), hashlib.sha256).hexdigest()

def _post(path: str, payload: dict = None):
    if payload is None:
        payload = {}
    payload['timestamp'] = int(round(time.time() * 1000))
    headers = {}
    if API_KEY and API_SECRET:
        signature = _sign_payload(payload)
        headers = {
            'X-AUTH-APIKEY': API_KEY,
            'X-AUTH-SIGNATURE': signature,
            'Content-Type': 'application/json'
        }
    url = BASE_URL.rstrip('/') + path
    try:
        res = requests.post(url, headers=headers, json=payload, timeout=10)
        return res.json()
    except Exception as e:
        return {'error': 'request_failed', 'message': str(e)}

def get_positions():
    # skeleton path; replace with correct futures positions endpoint
    path = '/exchange/v1/futures/positions'
    return _post(path, {})

def get_closed_trades():
    # skeleton path; replace with order history endpoint
    path = '/exchange/v1/futures/order_history'
    return _post(path, {'limit': 50})
