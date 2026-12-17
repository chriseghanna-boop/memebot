"""Rug check using the free rugcheck.xyz API."""
import logging

log = logging.getLogger("bot")

RUGCHECK = "https://api.rugcheck.xyz/v1/tokens/{mint}/report/summary"


def evaluate_report(data, settings):
    """Decide from a rugcheck summary whether a token is safe enough. Returns (ok, reason)."""
    risks = data.get("risks") or []
    allowed = [a.lower() for a in getattr(settings, "ALLOWED_DANGERS", [])]  # research: ignore chosen danger flags
    # Since Dec 17 ~10:30 UTC rugcheck reports "Low Liquidity: $0.00" for pools that really hold $10k+ and
    # sell fine. With RUGCHECK_ZERO_LIQ_GLITCH on, that exact reading is ignored; the bot's own liquidity
    # filter and the Jupiter sell check still have to pass before any buy.
    zero_glitch = getattr(settings, "RUGCHECK_ZERO_LIQ_GLITCH", False)
    dangers = [r.get("name", "?") for r in risks if r.get("level") == "danger"
               and not any(a in (r.get("name") or "").lower() for a in allowed)
               and not (zero_glitch and r.get("name") == "Low Liquidity"
                        and str(r.get("value", "")).replace("$", "").replace(",", "").strip() in ("0", "0.0", "0.00"))]
    if dangers:
        return False, "danger: " + ", ".join(dangers)
    blocked = [
        r.get("name", "?") for r in risks
        if any(b.lower() in (r.get("name") or "").lower() for b in settings.BLOCKED_RISKS)
    ]
    if blocked:
        return False, "blocked risk: " + ", ".join(blocked)
    score = data.get("score_normalised")
    if score is not None and score > settings.MAX_RUGCHECK_SCORE:
        return False, f"rugcheck score {score} > {settings.MAX_RUGCHECK_SCORE}"
    return True, "ok"


class SafetyChecker:
    def __init__(self, client, settings):
        self.client = client
        self.settings = settings
        self.cache = {}
        self.reports = {}

    def check(self, mint, settings=None):
        """settings: judge with another strategy's rules (multibot); reports are fetched once and shared."""
        if settings is not None and settings is not self.settings:
            if mint not in self.reports:
                self.check(mint)
            data = self.reports.get(mint)
            if data is None:
                return (not settings.REQUIRE_RUGCHECK), "rugcheck unavailable"
            return evaluate_report(data, settings)
        if mint in self.cache:
            return self.cache[mint]
        try:
            r = self.client.get(RUGCHECK.format(mint=mint), timeout=15)
            r.raise_for_status()
            data = r.json()
        except Exception as e:
            # Not cached, so it's retried next time.
            return (not self.settings.REQUIRE_RUGCHECK), f"rugcheck unavailable: {e}"
        self.reports[mint] = data
        result = evaluate_report(data, self.settings)
        self.cache[mint] = result
        return result
