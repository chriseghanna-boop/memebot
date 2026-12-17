"""Executes buys and sells: PaperTrader (fake money) and LiveTrader (real, via Jupiter)."""
import base64
import logging
import time
from dataclasses import dataclass

from scanner import WSOL

log = logging.getLogger("bot")
LAMPORTS = 1_000_000_000


@dataclass
class Fill:
    tokens: float   # tokens bought or sold (human units)
    sol: float      # SOL spent (buy) or received (sell)
    sig: str = ""   # transaction signature (live only)


class PaperTrader:
    """Simulates trades at the current market price, minus slippage and fees."""

    def __init__(self, settings, state):
        self.s = settings
        self.state = state

    def available_sol(self):
        return self.state["paper_balance"]

    def buy(self, market, sol):
        if self.state["paper_balance"] < sol + self.s.PAPER_FEE_SOL:
            raise RuntimeError("paper balance too low")
        tokens = sol * (1 - self.s.PAPER_SLIPPAGE_PCT / 100) / market.price_sol
        if getattr(self.s, "PAPER_AMM", False) and market.liquidity_usd > 0 and market.price_sol > 0:
            # honest paper: a pool only holds so much; a big buy moves the price (constant-product pool)
            y = market.liquidity_usd / 2 / (market.price_usd / market.price_sol)  # SOL in the pool
            x = y / market.price_sol                                             # coins in the pool
            tokens = min(tokens, x * sol / (y + sol) * (1 - self.s.PAPER_SLIPPAGE_PCT / 100))
        spent = sol + self.s.PAPER_FEE_SOL
        self.state["paper_balance"] -= spent
        return Fill(tokens, spent)

    def sell(self, pos, fraction, price_sol):
        tokens = pos["tokens"] * fraction
        gross = tokens * price_sol
        if getattr(self.s, "PAPER_AMM", False) and pos.get("sol_usd") and price_sol > 0:
            # honest paper: you can only take out what the pool holds (a pulled pool gives ~nothing back)
            y = pos.get("liq_usd", 0) / 2 / pos["sol_usd"]
            x = y / price_sol
            gross = min(gross, y * tokens / (x + tokens)) if y > 0 else 0.0
        received = max(0.0, gross * (1 - self.s.PAPER_SLIPPAGE_PCT / 100) - self.s.PAPER_FEE_SOL)
        self.state["paper_balance"] += received
        return Fill(tokens, received)


class LiveTrader:
    """Real trades: Jupiter builds the swap, we sign it locally and send it via your RPC."""

    def __init__(self, client, settings, rpc_url, private_key, jupiter_api_key=""):
        from solders.keypair import Keypair  # imported here so paper mode doesn't need it
        self.client = client
        self.s = settings
        self.rpc_url = rpc_url
        self.kp = Keypair.from_base58_string(private_key.strip())
        self.pubkey = str(self.kp.pubkey())
        self.headers = {"x-api-key": jupiter_api_key} if jupiter_api_key else {}

    # ---------- Solana RPC helpers ----------
    def _rpc(self, method, params):
        r = self.client.post(self.rpc_url, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, timeout=30)
        r.raise_for_status()
        d = r.json()
        if "error" in d:
            raise RuntimeError(f"RPC {method}: {d['error']}")
        return d["result"]

    def sol_balance(self):
        return self._rpc("getBalance", [self.pubkey, {"commitment": "confirmed"}])["value"] / LAMPORTS

    def available_sol(self):
        return self.sol_balance() - self.s.MIN_SOL_RESERVE

    def token_balance(self, mint):
        """Returns (raw_amount, decimals) for this token in the wallet (works for Token and Token-2022)."""
        res = self._rpc("getTokenAccountsByOwner", [
            self.pubkey, {"mint": mint}, {"encoding": "jsonParsed", "commitment": "confirmed"}])
        total, decimals = 0, 0
        for acc in res["value"]:
            ta = acc["account"]["data"]["parsed"]["info"]["tokenAmount"]
            total += int(ta["amount"])
            decimals = ta["decimals"]
        return total, decimals

    def _confirm(self, sig, timeout=60):
        deadline = time.time() + timeout
        while time.time() < deadline:
            st = self._rpc("getSignatureStatuses", [[sig], {"searchTransactionHistory": False}])["value"][0]
            if st:
                if st.get("err"):
                    raise RuntimeError(f"transaction failed: {st['err']} ({sig})")
                if st.get("confirmationStatus") in ("confirmed", "finalized"):
                    return
            time.sleep(1.5)
        raise TimeoutError(f"not confirmed after {timeout}s: {sig}")

    # ---------- Jupiter swap ----------
    def _swap(self, input_mint, output_mint, amount_raw):
        """Jupiter Ultra: Jupiter picks the route, slippage and fees, and lands the transaction itself
        (their own sender), which gets through far more reliably than sending it through our RPC."""
        from solders.message import to_bytes_versioned
        from solders.transaction import VersionedTransaction
        base = getattr(self.s, "JUPITER_ULTRA_URL", "https://lite-api.jup.ag/ultra/v1")
        q = self.client.get(f"{base}/order", headers=self.headers, timeout=15, params={
            "inputMint": input_mint, "outputMint": output_mint,
            "amount": str(int(amount_raw)), "taker": self.pubkey})
        q.raise_for_status()
        order = q.json()
        if not order.get("transaction"):
            raise RuntimeError(f"no Jupiter route: {order.get('error') or order.get('errorMessage') or order}")
        tx = VersionedTransaction.from_bytes(base64.b64decode(order["transaction"]))
        keys = list(tx.message.account_keys)[: tx.message.header.num_required_signatures]
        sigs = list(tx.signatures)
        sigs[keys.index(self.kp.pubkey())] = self.kp.sign_message(to_bytes_versioned(tx.message))
        signed = VersionedTransaction.populate(tx.message, sigs)
        r = self.client.post(f"{base}/execute", headers=self.headers, timeout=60, json={
            "signedTransaction": base64.b64encode(bytes(signed)).decode(), "requestId": order["requestId"]})
        r.raise_for_status()
        res = r.json()
        sig = res.get("signature", "")
        log.info("  tx https://solscan.io/tx/%s  (%s)", sig, res.get("status"))
        if res.get("status") != "Success":
            raise RuntimeError(f"swap failed: {res.get('error') or res.get('code')} ({sig})")
        return sig

    def buy(self, market, sol):
        before_sol = self.sol_balance()
        if before_sol - sol < self.s.MIN_SOL_RESERVE:
            raise RuntimeError(f"wallet balance {before_sol:.4f} SOL too low")
        before_tok, _ = self.token_balance(market.mint)
        sig = self._swap(WSOL, market.mint, sol * LAMPORTS)
        got, dec = 0, 0
        for _ in range(5):  # balances can lag a few seconds behind confirmation
            after_tok, dec = self.token_balance(market.mint)
            got = after_tok - before_tok
            if got > 0:
                break
            time.sleep(2)
        if got <= 0:
            raise RuntimeError(f"buy did not land ({sig})")
        spent = before_sol - self.sol_balance()  # includes fees (and one-time token account rent)
        return Fill(got / 10 ** dec, spent, sig)

    def sell(self, pos, fraction, price_sol):
        raw, dec = self.token_balance(pos["mint"])
        if raw == 0:
            return Fill(0, 0.0)
        amount = raw if fraction >= 0.999 else int(raw * fraction)
        before = self.sol_balance()
        sig = self._swap(pos["mint"], WSOL, amount)
        sold = 0
        for _ in range(5):
            after_raw, _ = self.token_balance(pos["mint"])
            sold = raw - after_raw
            if sold > 0:
                break
            time.sleep(2)
        if sold <= 0:
            raise RuntimeError(f"sell did not land ({sig})")
        received = self.sol_balance() - before
        if fraction >= 0.999:
            try:
                self.close_empty_accounts(pos["mint"])
            except Exception as e:  # never let this block trading
                log.warning("  could not close empty token account: %s", e)
        return Fill(sold / 10 ** dec, max(received, 0.0), sig)

    def close_empty_instructions(self, mint):
        """CloseAccount instructions for this wallet's EMPTY token accounts of `mint` (Token or Token-2022).
        Each new coin's token account locks ~0.002 SOL of rent; closing it after selling gives that back."""
        from solders.instruction import AccountMeta, Instruction
        from solders.pubkey import Pubkey
        res = self._rpc("getTokenAccountsByOwner", [
            self.pubkey, {"mint": mint}, {"encoding": "jsonParsed", "commitment": "confirmed"}])
        me = self.kp.pubkey()
        ixs = []
        for acc in res["value"]:
            if int(acc["account"]["data"]["parsed"]["info"]["tokenAmount"]["amount"]) != 0:
                continue
            program = Pubkey.from_string(acc["account"]["owner"])  # Token or Token-2022 program
            ixs.append(Instruction(program, bytes([9]), [  # 9 = CloseAccount
                AccountMeta(Pubkey.from_string(acc["pubkey"]), is_signer=False, is_writable=True),
                AccountMeta(me, is_signer=False, is_writable=True),   # rent goes back to the wallet
                AccountMeta(me, is_signer=True, is_writable=False)]))  # account owner
        return ixs

    def close_empty_accounts(self, mint):
        from solders.hash import Hash
        from solders.message import Message
        from solders.transaction import Transaction
        ixs = self.close_empty_instructions(mint)
        if not ixs:
            return None
        bh = self._rpc("getLatestBlockhash", [{"commitment": "confirmed"}])["value"]["blockhash"]
        tx = Transaction([self.kp], Message(ixs, self.kp.pubkey()), Hash.from_string(bh))
        sig = self._rpc("sendTransaction", [base64.b64encode(bytes(tx)).decode(), {
            "encoding": "base64", "preflightCommitment": "confirmed"}])
        log.info("  closed empty token account (rent back) https://solscan.io/tx/%s", sig)
        return sig
