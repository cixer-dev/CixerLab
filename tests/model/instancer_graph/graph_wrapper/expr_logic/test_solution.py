import pytest
import sympy as sp

from src.cixerlab.model.instancer_graph.graph_wrapper.expr_logic.solution \
    import Solution
from tests.model.instancer_graph.graph_wrapper.expr_logic.solution_data \
    import SolutionData


@pytest.fixture
def linear_equation():
    m, b, x = sp.symbols("m b x")

    return SolutionData(
        expr=m*x + b,
        known_symbols={m, b},
        symbol_to_solutions={
            x: [-b/m]
        },
        solution_to_dependencies={
            -b/m: {b, m}
        },
        symbol_to_dependencies={
            x: {b, m}
        }
    )


@pytest.fixture
def quadratic_equation() -> SolutionData:
    a, b, c, x = sp.symbols("a b c x")
    discriminant = sp.sqrt(b**2 - 4*a*c)
    negative_root = (-b - discriminant) / (2*a)
    positive_root = (-b + discriminant) / (2*a)

    return SolutionData(
        expr=a*x**2 + b*x + c,
        known_symbols={a, b, c},
        symbol_to_solutions={
            x: [negative_root, positive_root]
        },
        solution_to_dependencies={
            negative_root: {a, b, c},
            positive_root: {a, b, c},
        },
        symbol_to_dependencies={
            x: {a, b, c}
        },
    )


@pytest.fixture
def complex_constant() -> SolutionData:
    x = sp.symbols("x")

    return SolutionData(
        expr=sp.sqrt(sp.pi * x / 4 * sp.I),
        known_symbols=set(),
        symbol_to_solutions={x: [sp.Integer(0)]},
        solution_to_dependencies={sp.Integer(0): set()},
        symbol_to_dependencies={x: set()},
    )


@pytest.fixture
def diff_eq() -> SolutionData:
    y, x = sp.symbols("y x")
    eq = y - sp.diff((x**3-1)**100)
    known_symbols = {x}

    return SolutionData(
        expr=eq,
        known_symbols=known_symbols,
        symbol_to_solutions={
            y: [300 * x**2 * (x**3-1)**99]
        },
        solution_to_dependencies={
            300 * x**2 * (x**3-1)**99: {x}
        },
        symbol_to_dependencies={
            y: {x}
        }
    )


@pytest.fixture
def integral_eq() -> SolutionData:
    y, x = sp.symbols("y x")
    integrand = 2 * x * sp.cos(x**2)
    eq = y - sp.integrate(integrand, x)
    solution = sp.sin(x**2)

    return SolutionData(
        expr=eq,
        known_symbols={x},
        symbol_to_solutions={y: [solution]},  # type: ignore
        solution_to_dependencies={solution: {x}},  # type: ignore
        symbol_to_dependencies={y: {x}},
    )


@pytest.fixture(
    params=(
        "linear_equation",
        "quadratic_equation",
        "complex_constant",
        "diff_eq",
        "integral_eq",
    )
)
def data(request) -> SolutionData:
    return request.getfixturevalue(request.param)


class TestSolution:
    @pytest.fixture(autouse=True)
    def setup_solution(self, data: SolutionData) -> None:
        self.solution = Solution(data.expr, data.known_symbols)

    def test_symbol_to_solutions(self, data: SolutionData) -> None:
        assert data.symbol_to_solutions == self.solution.symbol_to_solutions

    def test_solution_to_dependencies(self, data: SolutionData) -> None:
        assert (
            data.solution_to_dependencies
            == self.solution.solution_to_dependencies
        )

    def test_symbol_to_dependencies(self, data: SolutionData) -> None:
        assert (
            data.symbol_to_dependencies
            == self.solution.symbol_to_dependencies
        )
