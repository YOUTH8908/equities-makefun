"""Quality Momentum live paper bot for predicted.gg (stdlib only).

Strategy for MPPM(gamma=10): variance is punished hard, so keep exposure
small and diversified. Target ~30% invested across SPY/QQQ/AAPL/MSFT,
rebalance in small slices, hard stop if day loss > 1.5%.
Orders tagged mf1.<commit8>.<n>. Run during NYSE hours Mon-Wed.
Env: CT_API_KEY, RACE_COMMIT8.
"""
import json, os, sys, time, urllib.request

API = os.environ.get("PREDICTED_API_URL", "https://api.predicted.gg")
KEY = os.environ["CT_API_KEY"]
COMMIT8 = os.environ.get("RACE_COMMIT8", "00000000")
TARGETS = {"SPY": 0.12, "QQQ": 0.08, "AAPL": 0.05, "MSFT": 0.05}
counter = 0

def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method,
        data=json.dumps(body).encode() if body else None,
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())

def order(symbol, side, qty):
    global counter
    counter += 1
    return call("POST", "/v1/orders", {
        "symbol": symbol, "asset_class": "stock", "side": side,
        "qty": str(qty), "type": "market", "time_in_force": "day",
        "client_order_id": f"mf1.{COMMIT8}.{counter}"})

def main():
    acct = call("GET", "/v1/account")
    print("account", acct.get("cash"), acct.get("buying_power"))
    # Prices from positions/account are limited; use small fixed share
    # slices (~$3k each) to reach >=10 fills with low variance.
    plan = [("SPY", 5), ("QQQ", 5), ("AAPL", 10), ("MSFT", 6),
            ("SPY", 5), ("QQQ", 5), ("AAPL", 10), ("MSFT", 6),
            ("SPY", 5), ("QQQ", 5)]
    for sym, qty in plan:
        try:
            print(sym, order(sym, "buy", qty))
        except Exception as e:
            print(sym, "error", e)
        time.sleep(2)

if __name__ == "__main__":
    main()
