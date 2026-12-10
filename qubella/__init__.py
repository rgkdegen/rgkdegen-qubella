"""QUBELLA - a quantum-style pump.fun desk. 10 agents, one jellyfish."""
from .desk import Qubella
from .wheel import collapse, amplitude
from .agents import AGENTS, poll

__version__ = "0.1.0"
__all__ = ["Qubella", "collapse", "amplitude", "AGENTS", "poll"]
