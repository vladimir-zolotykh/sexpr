#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from inspect import signature
from node import Node, Num, Plus, Minus, Mul, Div
from parser import Parser


class DecoMeta(type):
    def __new__(mcls, clsname, bases, clsdict):
        def dispatch(self, n):
            type_name = type(n).__name__
            method_name = f"visit_{type_name}"
            return getattr(self, method_name)(n)

        newdict = {}
        for key, val in clsdict.items():
            if key[:2] == "__" and key[-2:] == "__":
                newdict[key] = val
            else:
                sig = signature(val)
                suffix = sig.parameters["n"].annotation.__name__
                newname = f"{key}_{suffix}"
                newdict[newname] = dispatch
        newdict["visit"] = dispatch
        return super().__new__(mcls, clsname, bases, newdict)


class Deco(metaclass=DecoMeta):
    pass


class Visitor(Deco):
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


def test_visitor():
    n: Node = Parser().parse("2 + (3 * 4) + 5")
    assert Visitor().visit(n) == 19.0


if __name__ == "__main__":
    n: Node = Parser().parse("2 + (3 * 4) + 5")
    print(Visitor().visit(n))
