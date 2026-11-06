import sympy as sp
import numpy as np
import pytest

from src.cixerlab.model.instancer_graph.graph_wrapper.expr_logic.expr_analyzer \
    import ExpressionAnalyzer
from src.cixerlab.model.instancer_graph.graph_wrapper.expr_logic.solution \
    import Solution
from tests.model.instancer_graph.graph_wrapper.expr_logic.\
    expression_analyzer_data import ExpressionAnalyzerData


@pytest.fixture
def linear_eq():
    m, x, b = sp.symbols("m x b")

    return ExpressionAnalyzerData(
        expression=m*x + b,
        known_symbols_map={
            m: np.array([sp.euler]),
            b: 3 * sp.I
        },
        known_symbols={m, b},
        unknown_symbols={x},
        symbols_in_expr={m, x, b},
        formatted_symbol_to_dependency={
            "x": []
        }
    )


@pytest.fixture
def quadratic_eq() -> ExpressionAnalyzerData:
    a, b, c, x = sp.symbols("a b c x")
    expression = a*x**2 + b*x + c

    return ExpressionAnalyzerData(
        expression=expression,
        known_symbols_map={
            a: np.array([sp.Integer(1)]),
            b: np.array([sp.Integer(0)]),
            c: np.array([sp.Integer(-25)]),
        },
        known_symbols={a, b, c},
        unknown_symbols={x},
        symbols_in_expr={a, b, c, x},
        formatted_symbol_to_dependency={
            "x": []
        },
    )


@pytest.fixture
def complex_eq() -> ExpressionAnalyzerData:
    x = sp.symbols("x")
    expression = sp.sqrt(sp.pi * x / 4 * sp.I)

    return ExpressionAnalyzerData(
        expression=expression,
        known_symbols_map={},
        known_symbols=set(),
        unknown_symbols={x},
        symbols_in_expr={x},
        formatted_symbol_to_dependency={
            "x": []
        },
    )


@pytest.fixture(params=("linear_eq", "quadratic_eq", "complex_eq"))
def data(request) -> ExpressionAnalyzerData:
    return request.getfixturevalue(request.param)


class TestExpressionAnalyzer:
    @pytest.fixture(autouse=True)
    def setup_method(self, data: ExpressionAnalyzerData) -> None:
        self.analyzer = ExpressionAnalyzer(
            data.expression,
            data.known_symbols_map
        )

    def test_unknown_symbols(self, data: ExpressionAnalyzerData):
        assert data.unknown_symbols == self.analyzer.unknown_symbols

    def test_symbols_in_expr(self, data: ExpressionAnalyzerData):
        assert data.symbols_in_expr == self.analyzer.symbols_in_expr

    def test_solution(self):
        assert isinstance(self.analyzer.solution, Solution)

    def test_formatted_symbol_to_dependency(
        self,
        data: ExpressionAnalyzerData
            ):
        assert data.formatted_symbol_to_dependency \
            == self.analyzer.formatted_symbol_to_dependency
