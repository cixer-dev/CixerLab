import sympy as sp
import numpy as np

from src.model.instancer_graph.main import InstancerGraph


A, B, C, x, q, p = sp.symbols("A B C x q p")

known_symbols: dict[sp.Symbol, np.ndarray] = {
    A: np.array([sp.Integer(1), sp.Integer(20)], dtype=object),
    B: np.array([sp.Integer(0), sp.Integer(1)], dtype=object),
    C: np.array([sp.Integer(-25), sp.Integer(30)], dtype=object),
}

expressions = (
    A * x**3 + B * x**2 + C * x + C,
    q - x**sp.Rational(1, 2)
)

instance \
    = InstancerGraph(
        known_symbols,
        expressions
        )
