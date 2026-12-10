"""Paper market. Synthetic price paths for well-known Solana memecoin tickers.

Nothing here touches a wallet or an exchange. Tickers are real names, prices are
generated so the desk can be run, tested and watched offline.
"""
import random
from dataclasses import dataclass

TICKERS = ["WIF", "BONK", "POPCAT", "FARTCOIN", "PNUT", "MOODENG", "GOAT", "CHILLGUY", "MEW", "GIGA"]
TRAPS = ["RUGME", "SCAMZ", "HONEYPOT", "DEVDUMP", "BUNDLE", "LOLRUG"]


@dataclass
class Token:
    symbol: str
    closes: list
    whale_net_sol: float
    mentions_per_min: float
    buy_vol: float
    sell_vol: float
    dev_sold: bool
    lp_locked: bool
    top10_pct: float
    bundle_wallets: int
    liquidity_sol: float
    drift: float = 0.0
    vol: float = 0.06

    @property
    def price(self):
        return self.closes[-1]


@dataclass
class Position:
    token: Token
    sol: float
    entry: float
    peak: float = 0.0
    age: int = 0


class PaperMarket:
    def __init__(self, seed=None):
        self.rng = random.Random(seed)

    def token(self, symbol=None):
        r = self.rng
        trap = symbol is None and r.random() < 0.35
        sym = symbol or (r.choice(TRAPS) if trap else r.choice(TICKERS))
        good = not trap and r.random() < 0.6
        drift = r.uniform(0.0, 0.02) if good else r.uniform(-0.03, 0.004)
        closes = [r.uniform(0.01, 2.0)]
        for _ in range(20):
            closes.append(closes[-1] * (1 + drift + r.gauss(0, 0.04)))
        return Token(
            symbol=sym, closes=closes,
            whale_net_sol=r.gauss(14 if good else -6, 10),
            mentions_per_min=max(0.0, r.gauss(40 if good else 12, 15)),
            buy_vol=r.uniform(55, 90) if good else r.uniform(20, 60),
            sell_vol=r.uniform(10, 45),
            dev_sold=trap and r.random() < 0.7,
            lp_locked=not (trap and r.random() < 0.6),
            top10_pct=r.uniform(55, 90) if trap else r.uniform(12, 38),
            bundle_wallets=r.randint(8, 40) if trap else r.randint(0, 4),
            liquidity_sol=r.uniform(5, 40) if trap else r.uniform(80, 900),
            drift=drift,
        )

    def scan(self, n=3):
        """Candidates for one collapse: n tokens seen at the same moment."""
        return [self.token() for _ in range(n)]

    def tick(self, tok):
        r = self.rng
        tok.closes.append(tok.price * (1 + tok.drift + r.gauss(0, tok.vol)))
        return tok.price
