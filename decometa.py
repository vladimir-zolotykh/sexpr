#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from itertools import islice
from inspect import signature
from node import Node, Num, Plus, Minus, Mul, Div
from parser import Parser


class MultiDict(dict):
    def __setitem__(self, key, val):
        if key[:2] == "__" and key[-2:] == "__":
            super().__setitem__(key, val)
        elif key == "_visit":
            super().__setitem__("visit", val)
        else:
            it = iter(signature(val).parameters.values())
            suffix = next(islice(it, 1, 2)).annotation.__name__
            newkey = f"{key}_{suffix}"
            super().__setitem__(newkey, val)


class DecoMeta(type):
    def __new__(mcls, clsname, bases, clsdict):
        def visit(self, n):
            name = f"visit_{type(n).__name__}"
            method = getattr(self, name, None)
            if method:
                return method(n)
            else:
                raise TypeError(f"{name} not found")

        clsdict["_visit"] = visit
        return super().__new__(mcls, clsname, bases, clsdict)

    @classmethod
    def __prepare__(mcs, name, bases, /, **kwargs):
        return MultiDict()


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
