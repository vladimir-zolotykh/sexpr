#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from multidispatch import MultiDispatch
from Node import Node, Num, Plus, Minus, Mul, Div
from parser import Parser


class Visitor(metaclass=MultiDispatch):
    def visit(self, n: Num) -> float:
        return float(n.val)

    def visit(self, n: Plus) -> float:  # noqa: F811
        return self.visit(n.left) + self.visit(n.right)

    def visit(self, n: Minus) -> float:  # noqa: F811
        return self.visit(n.left) - self.visit(n.right)

    def visit(self, n: Mul) -> float:  # noqa: F811
        return self.visit(n.left) * self.visit(n.right)

    def visit(self, n: Div) -> float:  # noqa: F811
        return self.visit(n.left) / self.visit(n.right)


if __name__ == "__main__":
    n: Node = Parser().parse("2 + (3 * 4) + 5")
    print(Visitor().visit(n))
