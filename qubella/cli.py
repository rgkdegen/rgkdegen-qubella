"""python -m qubella  - run the quantum desk on the paper market."""
import argparse
import sys
import time

from .desk import Qubella

C = {"BUY": "\033[94m", "SELL": "\033[92m", "FLAT": "\033[90m", "HOLD": "\033[90m", "LOSS": "\033[91m", "end": "\033[0m"}


def main(argv=None):
    ap = argparse.ArgumentParser(prog="qubella", description="10 agents. superposition. one collapse.")
    ap.add_argument("--steps", type=int, default=400)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--start", type=float, default=20.0)
    ap.add_argument("--min-agree", type=int, default=9)
    ap.add_argument("--fast", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)
    q = Qubella(start=a.start, seed=a.seed, min_agree=a.min_agree)
    for _ in range(a.steps):
        e = q.step()
        if a.quiet or e.kind in ("HOLD", "FLAT"):
            continue
        col = C["LOSS"] if e.kind == "SELL" and e.pnl < 0 else C[e.kind]
        money = f"{e.pnl:+.2f}" if e.kind == "SELL" else ""
        print(f"{col}{e.kind:<5}{C['end']} ${e.symbol:<9} {money:>10}  {e.note}")
        if not a.fast:
            time.sleep(0.04)
    s = q.stats()
    print(f"\n${a.start:.2f} -> ${s['balance']:,.2f} · {s['trades']} trades · {s['wins']} wins · "
          f"{s['vetoes']} coins vetoed · best {s['best']:+.2f} · worst {s['worst']:+.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
