#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from node import Node, Num, Plus, Minus, Mul, Div
from parser import Parser


class Visitor:
    def visit(self, n: Node) -> float:
        self.method_name = f"visit_{type(n).__name__}"
        method = getattr(self, self.method_name, self.visit_generic)
        return method(n)

    def visit_generic(self, n: Node) -> None:
        raise TypeError(f"{self.method_name} not found")

    def visit_Num(self, n: Num) -> float:
        return float(n.val)

    def visit_Plus(self, n: Plus) -> float:
        return self.visit(n.left) + self.visit(n.right)

    def visit_Minus(self, n: Minus) -> float:
        return self.visit(n.left) + self.visit(n.right)

    def visit_Mul(self, n: Mul) -> float:
        return self.visit(n.left) * self.visit(n.right)

    def visit_Div(self, n: Div) -> float:
        return self.visit(n.left) / self.visit(n.right)


if __name__ == "__main__":
    n: Node = Parser().parse("2 + (3 * 4) + 5")
    print(Visitor().visit(n))
