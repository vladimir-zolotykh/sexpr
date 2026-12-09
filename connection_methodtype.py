#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from __future__ import annotations
from types import MethodType

# from enum import Enum


class Connection:
    def __init__(self, state: type[State]):
        self.update_methods(state)

    def update_methods(self, state: type[State]):
        for name in ("open", "close", "read", "write"):
            # self.name = MethodType(state.name, self)
            MethodType(state.name, self)


class State:
    def __init__(self, conn: Connection):
        self._conn = conn


class Open(State):
    def open(self):
        raise RuntimeError("cannot open")

    def close(self):
        print(f"close {self}")
        self._conn.update_methods(self.__class__)

    def read(self):
        print(f"read {self}")

    def write(self, data):
        print(f"write {data} to {self}")


class Closed(State):
    def open(self):
        print(f"open {self}")
        self._conn.update_methods(self.__class__)

    def close(self):
        raise RuntimeError("cannon close")

    def read(self):
        raise RuntimeError("cannot read")

    def write(self, data):
        raise RuntimeError("cannot write")


if __name__ == "__main__":
    c = Connection()
    print(c.state)
    try:
        c.read()  # TypeError: cannot read closed connection
    except TypeError as exc:
        print(exc)
    c.open()
    c.read()
    c.write("hello")  # writing
    c.close()
    print(c.state)
