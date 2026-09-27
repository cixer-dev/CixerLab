import sympy as sp

from src.model.instancer_graph.main import InstancerGraph


F, m, a, x, q, p = sp.symbols("F m a x q p")
known_symbols: dict[sp.Expr, list[sp.Number]] = {
    F: [sp.Integer(8)],
    a: [sp.Integer(15)],
    m: [sp.Integer(1)]
    }
expressions = (
    m*x**2 + F*x + a,
    q - p,
    q - x
)
instance \
    = InstancerGraph(
        known_symbols,
        expressions
        )
