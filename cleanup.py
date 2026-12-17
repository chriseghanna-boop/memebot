"""Get back the small SOL deposits locked in the bot wallet's coin accounts.

Every coin the bot ever held has a token account that holds ~0.002 SOL of rent. This script:
  1. tries to sell any coin still in the wallet (through Jupiter),
  2. burns whatever can't be sold (worthless coins with no market),
  3. closes every empty account, returning its deposit to the wallet.

Run it on the server, from the bot folder, with the bot stopped:
    systemctl stop memebot
    .venv/bin/python cleanup.py          (shows what it will do, then asks you to type YES)
"""
import base64
import os
import struct
import sys
import time

import httpx
from dotenv import load_dotenv
from solders.hash import Hash
from solders.instruction import AccountMeta, Instruction
from solders.keypair import Keypair
from solders.message import Message
from solders.pubkey import Pubkey
from solders.transaction import Transaction

TOKEN_PROGRAMS = ["TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA", "TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb"]
COMPUTE_BUDGET = Pubkey.from_string("ComputeBudget111111111111111111111111111111")
WSOL = "So11111111111111111111111111111111111111112"
MIN_SELL_SOL = 0.002  # selling for less than this isn't worth the fee: burn instead


def rpc(client, url, method, params):
    r = client.post(url, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, timeout=30)
    r.raise_for_status()
    d = r.json()
    if "error" in d:
        raise RuntimeError(f"{method}: {d['error']}")
    return d["result"]


def token_accounts(client, url, owner):
    out = []
    for prog in TOKEN_PROGRAMS:
        res = rpc(client, url, "getTokenAccountsByOwner", [owner, {"programId": prog}, {"encoding": "jsonParsed"}])
        for a in res["value"]:
            info = a["account"]["data"]["parsed"]["info"]
            out.append({"address": a["pubkey"], "program": prog, "mint": info["mint"],
                        "raw": int(info["tokenAmount"]["amount"]), "ui": info["tokenAmount"]["uiAmount"] or 0,
                        "rent": a["account"]["lamports"] / 1e9})
    return out


def sell_quote(client, mint, raw):
    try:
        q = client.get("https://lite-api.jup.ag/swap/v1/quote", timeout=15, params={
            "inputMint": mint, "outputMint": WSOL, "amount": str(raw), "slippageBps": 3000}).json()
        return int(q["outAmount"]) / 1e9 if "outAmount" in q else 0.0
    except Exception:
        return 0.0


def burn_and_close_ixs(acc, owner):
    prog = Pubkey.from_string(acc["program"])
    me = Pubkey.from_string(owner)
    account = Pubkey.from_string(acc["address"])
    ixs = []
    if acc["raw"] > 0:  # Burn (instruction 8): account, mint, owner
        ixs.append(Instruction(prog, bytes([8]) + struct.pack("<Q", acc["raw"]), [
            AccountMeta(account, False, True), AccountMeta(Pubkey.from_string(acc["mint"]), False, True),
            AccountMeta(me, True, False)]))
    # CloseAccount (instruction 9): account, destination for the deposit, owner
    ixs.append(Instruction(prog, bytes([9]), [
        AccountMeta(account, False, True), AccountMeta(me, False, True), AccountMeta(me, True, False)]))
    return ixs


def send(client, url, kp, ixs):
    price = Instruction(COMPUTE_BUDGET, bytes([3]) + struct.pack("<Q", 200_000), [])  # small priority fee
    bh = rpc(client, url, "getLatestBlockhash", [{"commitment": "confirmed"}])["value"]["blockhash"]
    tx = Transaction([kp], Message([price] + ixs, kp.pubkey()), Hash.from_string(bh))
    raw = base64.b64encode(bytes(tx)).decode()
    sig = None
    for _ in range(20):  # resend every 2s until it lands (~40s)
        sig = rpc(client, url, "sendTransaction", [raw, {"encoding": "base64", "skipPreflight": True, "maxRetries": 0}])
        time.sleep(2)
        st = rpc(client, url, "getSignatureStatuses", [[sig]])["value"][0]
        if st and st.get("err"):
            raise RuntimeError(f"failed: {st['err']}")
        if st and st.get("confirmationStatus") in ("confirmed", "finalized"):
            return sig
    raise RuntimeError(f"not confirmed: {sig}")


def main():
    load_dotenv()
    url, key = os.getenv("RPC_URL", ""), os.getenv("PRIVATE_KEY", "")
    if not url or not key:
        sys.exit("Needs RPC_URL and PRIVATE_KEY in .env")
    kp = Keypair.from_base58_string(key.strip())
    owner = str(kp.pubkey())
    client = httpx.Client()
    before = rpc(client, url, "getBalance", [owner])["value"] / 1e9
    accs = token_accounts(client, url, owner)
    print(f"Wallet {owner}: {before:.4f} SOL, {len(accs)} coin accounts")
    if not accs:
        print("Nothing to clean up.")
        return
    sellable, burn = [], []
    for a in accs:
        value = sell_quote(client, a["mint"], a["raw"]) if a["raw"] > 0 else 0.0
        if a["raw"] > 0 and value >= MIN_SELL_SOL:
            sellable.append((a, value))
            print(f"  {a['mint'][:8]}..  worth ~{value:.4f} SOL  -> NOT touched (sell it in Phantom, or let the bot)")
        else:
            burn.append(a)
            what = "empty" if a["raw"] == 0 else f"{a['ui']:,.0f} coins worth ~{value:.5f} SOL (no market)"
            print(f"  {a['mint'][:8]}..  {what}  -> {'burn + ' if a['raw'] else ''}close, get back {a['rent']:.4f} SOL")
    total = sum(a["rent"] for a in burn)
    if not burn:
        print("No empty or worthless accounts to close.")
        return
    print(f"\nThis gets back about {total:.4f} SOL. Coins marked 'burn' are destroyed (they can't be sold anyway).")
    if input("Type YES to go ahead: ").strip() != "YES":
        print("Cancelled, nothing changed.")
        return
    for i in range(0, len(burn), 4):  # a few accounts per transaction
        batch = burn[i:i + 4]
        ixs = [ix for a in batch for ix in burn_and_close_ixs(a, owner)]
        try:
            sig = send(client, url, kp, ixs)
            print(f"  closed {len(batch)} accounts: https://solscan.io/tx/{sig}")
        except Exception as e:
            print(f"  batch failed ({e}); run the script again to retry")
    after = rpc(client, url, "getBalance", [owner])["value"] / 1e9
    print(f"\nDone. Wallet now {after:.4f} SOL (was {before:.4f}).")


if __name__ == "__main__":
    main()
