def buy_ce_strategy(spot_price, support, option_chain_df, rr_ratio=2):
    option_chain_df["diff"] = abs(option_chain_df["strikePrice"] - spot_price)
    atm = option_chain_df[option_chain_df["option_type"] == "CE"].sort_values("diff").iloc[0]

    if spot_price > support and atm["changeinOpenInterest"] > 0:
        entry = atm["lastPrice"]
        stoploss = entry * 0.9
        target = entry + (entry - stoploss) * rr_ratio

        return {
            "action": "BUY_CE",
            "symbol": atm["tradingsymbol"],
            "strike": atm["strikePrice"],
            "entry": round(entry, 2),
            "target": round(target, 2),
            "stoploss": round(stoploss, 2),
            "reason": f"Spot {spot_price} > support {support}, CE OI rising"
        }
    return None
