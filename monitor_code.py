def get_token_raw(addr):
    try:
        payload = {"jsonrpc":"2.0","id":1,"method":"getTokenAccountsByOwner","params":[str(keypair.pubkey()),{"mint":addr},{"encoding":"jsonParsed"}]}
        r = requests.post(QUICKNODE_RPC, json=payload, timeout=20).json()
        total = 0
        for item in r.get("result",{}).get("value",[]):
            info = item["account"]["data"]["parsed"]["info"]
            total += int(info["tokenAmount"]["amount"])
        return total
    except Exception as e:
        print(f"[EXIT] Cek saldo token error: {e}")
        return 0
        def monitor_position(addr, symbol, entry_price):
    if PAPER_TRADE or not entry_price:
        print("[EXIT] Paper trade, monitor jual simulasi saja")
        return
    print(f"[EXIT] Monitor {symbol} entry ${entry_price} TP1 +80% TP2 +200% SL -35%")
    peak = entry_price
    tp1_done = False
    start = time.time()
    while time.time() - start < 21600:
        time.sleep(20)
        ov = get_birdeye_overview(addr)
        price = ov.get("price", 0) if isinstance(ov, dict) else 0
        if not price:
            continue
        peak = max(peak, price)
        pnl = (price / entry_price - 1) * 100
        print(f"[EXIT] {symbol} harga ${price} PnL {pnl:.1f}%")
        percent = 0
        reason = ""
        if pnl <= -35:
            percent, reason = 100, "SL -35%"
        elif pnl >= 200:
            percent, reason = 100, "TP2 +200%"
        elif pnl >= 80 and not tp1_done:
            percent, reason = 50, "TP1 +80%"
            tp1_done = True
        elif peak >= entry_price * 1.5 and price <= peak * 0.8:
            percent, reason = 100, "Trailing -20%"
        if percent:
            raw = get_token_raw(addr)
            amount = int(raw * percent / 100)
            print(f"[EXIT] {reason} jual {percent}% raw={amount}")
            if amount > 0:
                tx = swap_token_to_sol(addr, amount)
                log_trade({"type": "sell", "symbol": symbol, "address": addr, "percent": percent, "reason": reason, "pnl_pct": pnl, "tx": tx, "paper": PAPER_TRADE})
            if percent == 100:
                break
