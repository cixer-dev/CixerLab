import sympy as sp

from src.model.instancer_graph.main import InstancerGraph


F, m, a, v, t, x = sp.symbols("F m a v t x")
known_vars = {
    "F": sp.Rational(10)
}
equations = (
    F - m**2 * a,
    a - v * t,
    v - x / t
)
instance \
    = InstancerGraph(
        known_vars,
        equations
        )
