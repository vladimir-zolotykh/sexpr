from parser import Parser
from node import Node
import pytest


def test_parser_node():
    n: Node = Parser().parse("2 + (3 * 4) + 5")
    assert str(n) == "Plus(Plus(2.0, Mul(3.0, 4.0)), 5.0)"


@pytest.mark.parametrize(
    "sexpr",
    [
        "2 + (3 * 4) + 5",
        "2 + ((12 * 3) / 3) + 5",
    ],
)
def test_parser_float(sexpr):
    n: Node = Parser().parse(sexpr)
    assert float(n) == eval(sexpr)
