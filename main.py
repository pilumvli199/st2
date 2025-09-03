import time
from config import INDICES, FNO_STOCKS
from login.angel_login import angel_login
from data.data_fetch import fetch_instruments, fetch_option_chain
from strategies.buy_ce import buy_ce_strategy
from strategies.buy_pe import buy_pe_strategy

def run_bot():
    obj, jwt_token, refresh_token = angel_login()
    if not jwt_token:
        print("❌ Login failed, skipping cycle")
        return

    df = fetch_instruments()
    symbols = INDICES + FNO_STOCKS

    for symbol in symbols:
        try:
            expiry = df[df["symbol"] == symbol]["expiry"].min()
            chain = fetch_option_chain(obj.api_key, obj.client_id, jwt_token, symbol, expiry)

            if chain.empty:
                print(f"⚠️ No option chain for {symbol}")
                continue

            spot_price = chain["strikePrice"].median()
            support = chain["strikePrice"].min()
            resistance = chain["strikePrice"].max()

            ce_signal = buy_ce_strategy(spot_price, support, chain)
            pe_signal = buy_pe_strategy(spot_price, resistance, chain)

            if ce_signal:
                print("✅ CE Signal:", ce_signal)
            if pe_signal:
                print("✅ PE Signal:", pe_signal)

        except Exception as e:
            print(f"⚠️ Error processing {symbol}: {e}")

if __name__ == "__main__":
    while True:
        run_bot()
        time.sleep(300)  # every 5 minutes
