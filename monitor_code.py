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
