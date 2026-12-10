"""The 10 agents. One tentacle each. Every agent returns a score in [0, 1];
RUG CHECK can also return a hard veto that removes a coin from the superposition."""
from dataclasses import dataclass


@dataclass
class Vote:
    agent: str
    score: float
    veto: bool = False
    note: str = ""


def _clip(x):
    return max(0.0, min(1.0, x))


def scanner(t):
    return Vote("SCANNER", _clip(len(t.closes) / 20), note="fresh pair")


def whales(t):
    return Vote("WHALES", _clip(0.5 + t.whale_net_sol / 40), note=f"net {t.whale_net_sol:+.1f} SOL")


def rug_check(t):
    reasons = []
    if t.dev_sold:
        reasons.append("dev sold")
    if not t.lp_locked:
        reasons.append("LP unlocked")
    if t.top10_pct > 50:
        reasons.append(f"top10 {t.top10_pct:.0f}%")
    if t.bundle_wallets > 6:
        reasons.append(f"{t.bundle_wallets} bundled wallets")
    return Vote("RUG CHECK", 0.0 if reasons else 1.0, veto=bool(reasons), note=", ".join(reasons) or "clean")


def volume(t):
    share = t.buy_vol / max(1e-9, t.buy_vol + t.sell_vol)
    return Vote("VOLUME", _clip((share - 0.4) / 0.4), note=f"buy share {share:.0%}")


def mentions(t):
    return Vote("MENTIONS", _clip(t.mentions_per_min / 60), note=f"{t.mentions_per_min:.0f}/min on X")


def dev(t):
    return Vote("DEV", 0.1 if t.dev_sold else 0.9, note="dev holding" if not t.dev_sold else "dev out")


def liquidity(t):
    return Vote("LIQUIDITY", _clip(t.liquidity_sol / 300), note=f"{t.liquidity_sol:.0f} SOL pool")


def momentum(t):
    c = t.closes
    ch = c[-1] / c[-8] - 1 if len(c) > 8 else 0
    stretched = ch > 0.6
    return Vote("MOMENTUM", _clip(0.5 + ch * 2) * (0.5 if stretched else 1), note=f"{ch:+.0%} 8 bars")


def sniper(t):
    return Vote("SNIPER", 0.8 if t.liquidity_sol > 60 else 0.3, note="route ok" if t.liquidity_sol > 60 else "thin route")


def exit_agent(t):
    return Vote("EXIT", 0.7, note="tp 1.4x-2.5x, trail 18%")


AGENTS = [scanner, whales, rug_check, volume, mentions, dev, liquidity, momentum, sniper, exit_agent]


def poll(token):
    return [a(token) for a in AGENTS]
