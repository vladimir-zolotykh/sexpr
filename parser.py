#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK

from typing import Iterator, Callable
from node import Node, Plus, Minus, Div, Mul, Num
from iter_tokens import (
    Symbol,
    Token,
    iter_tokens,
    NUM,
    PLUS,
    MINUS,
    MUL,
    DIV,
    LPAREN,
    RPAREN,
)


class Parser:
    def __init__(self):
        self.tok: Token | None = None
        self.tokens: Iterator[Token] = None

    def parse(self, sexpr: str) -> Node:
        self.tokens = iter_tokens(sexpr)
        self._advance()
        return self.expr()

    def do_while(self, method, syms):
        sym_to_cls = {PLUS: Plus, MINUS: Minus, MUL: Mul, DIV: Div}
        res: Node = method()
        while (tok := self.tok) and tok in syms:
            self._consume()
            res = sym_to_cls[tok.sym](res, method())
        return res

    def expr(self) -> Node:
        return self.do_while(self.term, (PLUS, MINUS))

    def term(self) -> Node:
        return self.do_while(self.factor, (MUL, DIV))

    def factor(self) -> Node:
        if self.tok == LPAREN:
            self._consume()
            res = self.expr()
            self._expect(RPAREN)
        else:
            res = Num(float(self.tok.val))
            self._consume()
        return res

    def _advance(self) -> Token:
        self.tok = next(self.tokens, None)
        return self.tok

    def _consume(self) -> None:
        self.tok = next(self.tokens, None)

    def _expect(self, expected: Token) -> None:
        if self.tok != expected:
            raise SyntaxError(f"{self.tok!r} expected {expected}")
        self._consume()


if __name__ == "__main__":
    n: Node = Parser().parse("2 + (3 * 4) + 5")
    print(n)
    print(float(n))
