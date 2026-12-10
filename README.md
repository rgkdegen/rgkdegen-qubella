<p align="center">
  <img src="assets/banner.png" alt="QUBELLA - Quantum Desk for pump.fun">
</p>

<p align="center">
  <img src="assets/demo.gif" width="420" alt="QUBELLA terminal demo">
</p>

---

A jellyfish has no brain. QUBELLA has ten agents instead.

Most bots look at one coin and decide yes or no. QUBELLA looks at several coins at the same moment and keeps all of them open until the agents force a decision. Every trade starts as a superposition and ends as a single collapse.

## The 10 tentacles

| Agent | What it reads |
|---|---|
| `SCANNER` | fresh pairs on pump.fun |
| `WHALES` | net SOL flow from large wallets |
| `RUG CHECK` | hard veto: dev sold, LP unlocked, top-10 concentration, bundled wallets |
| `VOLUME` | buy share of the tape |
| `MENTIONS` | mentions per minute on X |
| `DEV` | is the dev still holding |
| `LIQUIDITY` | pool depth in SOL |
| `MOMENTUM` | move over the last 8 bars, penalises overstretched pumps |
| `SNIPER` | can the order be routed without heavy slippage |
| `EXIT` | take profit, stop, trailing stop, time exit |

## Superposition → collapse

```
scan        3 coins at once            |ψ⟩ = a|WIF⟩ + b|POPCAT⟩ + c|PNUT⟩
amplitude   sqrt(mean agent score)     RUG CHECK veto  ->  amplitude = 0
probability |a|² / Σ|amp|²             e.g.  41% / 33% / 26%
collapse    most probable coin         only if >= 9 of 10 agents agree
buy         one coin, full size
exit        EXIT agent has the last word
```

If no coin gets 9 of 10 agents, the wheel does not collapse and the desk stays flat.

## Run it

```bash
git clone https://github.com/rgkdegen/rgkdegen-qubella
cd rgkdegen-qubella
python -m qubella --seed 7
```

```
BUY   $POPCAT                p=52% · 10/10 agree · size 100%
SELL  $POPCAT      +4283.30  1.27x · time exit
BUY   $MEW                   p=56% · 9/10 agree · size 100%
SELL  $MEW        +11629.18  1.65x · time exit
...
$20.00 -> $26,774.80 · 46 trades · 33 wins · 78 coins vetoed
```

Options: `--start 20` `--steps 400` `--min-agree 9` `--fast` `--quiet`

Tests: `python -m pytest -q`

## The terminal

<p align="center">
  <img src="assets/terminal.jpg" width="480" alt="QUBELLA quantum desk">
</p>

The wheel shows the 10 agents around the core model, the coins on the outer orbit, the candidate lines with their probabilities, and the chart of whatever the wheel collapsed on.

## Note

Tickers are real Solana memecoins. Prices in this repo come from `PaperMarket`, a synthetic simulator, and no wallet or exchange is connected. This is a research toy, not financial advice.

---

built by RGK
