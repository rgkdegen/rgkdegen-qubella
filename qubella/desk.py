"""QUBELLA quantum desk: scan -> superposition -> collapse -> buy -> exit."""
from dataclasses import dataclass

from .market import PaperMarket, Position
from .wheel import collapse


@dataclass
class Event:
    kind: str           # QSCAN, VETO, FLAT, BUY, SELL
    symbol: str = ""
    pnl: float = 0.0
    note: str = ""


class Qubella:
    def __init__(self, start=20.0, seed=None, min_agree=9, tp=2.2, sl=0.88, trail=0.18, max_bars=14):
        self.market = PaperMarket(seed)
        self.balance = start
        self.start = start
        self.pos = None
        self.min_agree, self.tp, self.sl, self.trail, self.max_bars = min_agree, tp, sl, trail, max_bars
        self.trades, self.wins, self.vetoes = [], 0, 0

    def step(self):
        if self.pos:
            return self._manage()
        cands = self.market.scan(3)
        c = collapse(cands, self.min_agree)
        self.vetoes += len(c.vetoed)
        if c.token is None:
            return Event("FLAT", note=f"no collapse · agree {c.agree}/10 · vetoed {','.join(c.vetoed) or '-'}")
        size = self.balance
        self.pos = Position(c.token, size, c.token.price, peak=c.token.price)
        self.balance -= size
        return Event("BUY", c.token.symbol, note=f"p={c.prob:.0%} · {c.agree}/10 agree · size 100%")

    def _manage(self):
        p = self.pos
        px = self.market.tick(p.token)
        p.age += 1
        p.peak = max(p.peak, px)
        r = px / p.entry
        reason = None
        if r >= self.tp:
            reason = "take profit"
        elif r <= self.sl:
            reason = "stop"
        elif p.peak / p.entry > 1.3 and px <= p.peak * (1 - self.trail):
            reason = "trailing stop"
        elif p.age >= self.max_bars:
            reason = "time exit"
        if not reason:
            return Event("HOLD", p.token.symbol, note=f"{r:.2f}x")
        value = p.sol * r
        pnl = value - p.sol
        self.balance += value
        self.trades.append(pnl)
        self.wins += pnl > 0
        self.pos = None
        return Event("SELL", p.token.symbol, pnl, note=f"{r:.2f}x · {reason}")

    def stats(self):
        bal = self.balance + (self.pos.sol * self.pos.token.price / self.pos.entry if self.pos else 0)
        return {"balance": bal, "trades": len(self.trades), "wins": self.wins, "vetoes": self.vetoes,
                "best": max(self.trades, default=0.0), "worst": min(self.trades, default=0.0)}
