"""Superposition and collapse.

Before every trade QUBELLA holds several candidate coins at once. Each candidate
gets an amplitude from the agents' votes; probabilities are |amplitude|^2,
normalised. Vetoed coins get amplitude 0. The wheel then collapses onto the
most probable coin, but only if enough agents agree."""
import math
from dataclasses import dataclass, field

from .agents import poll


@dataclass
class Collapse:
    token: object
    prob: float
    agree: int
    probs: dict = field(default_factory=dict)
    vetoed: list = field(default_factory=list)
    votes: list = field(default_factory=list)


def amplitude(votes):
    if any(v.veto for v in votes):
        return 0.0
    return math.sqrt(sum(v.score for v in votes) / len(votes))


def collapse(candidates, min_agree=9, agree_at=0.5):
    amps, polls, vetoed = {}, {}, []
    for t in candidates:
        vs = poll(t)
        polls[t.symbol] = vs
        a = amplitude(vs)
        if a == 0.0:
            vetoed.append(t.symbol)
        amps[t.symbol] = a
    z = sum(a * a for a in amps.values())
    if z == 0:
        return Collapse(None, 0.0, 0, {k: 0.0 for k in amps}, vetoed)
    probs = {k: a * a / z for k, a in amps.items()}
    best = max(candidates, key=lambda t: probs[t.symbol])
    agree = sum(1 for v in polls[best.symbol] if v.score >= agree_at)
    if agree < min_agree:
        return Collapse(None, probs[best.symbol], agree, probs, vetoed, polls[best.symbol])
    return Collapse(best, probs[best.symbol], agree, probs, vetoed, polls[best.symbol])
