from qubella import Qubella, collapse, AGENTS
from qubella.market import PaperMarket


def test_ten_agents():
    assert len(AGENTS) == 10


def test_probabilities_sum_to_one():
    m = PaperMarket(seed=1)
    for _ in range(50):
        c = collapse(m.scan(3), min_agree=0)
        if c.probs and sum(c.probs.values()) > 0:
            assert abs(sum(c.probs.values()) - 1) < 1e-9


def test_rug_is_never_bought():
    m = PaperMarket(seed=2)
    for _ in range(300):
        c = collapse(m.scan(3), min_agree=0)
        if c.token is not None:
            assert not c.token.dev_sold and c.token.lp_locked


def test_desk_runs():
    q = Qubella(seed=3)
    for _ in range(500):
        q.step()
    s = q.stats()
    assert s["balance"] > 0 and s["trades"] > 0
