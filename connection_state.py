#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from functools import partial
import textwrap


class Connection:
    def __init__(self):
        self.state = Closed

    def __repr__(self):
        return f"Connection({self.state.__name__})"

    def set_state(self, new):
        self.state = new

    def __getattr__(self, name):
        if name in ("open", "close", "read", "write"):
            if hasattr(self.state, name):
                return partial(getattr(self.state, name), self)
            else:
                raise AttributeError(
                    f"{type(self).__name__!r} object has no attribute {name!r}"
                )


class State:
    pass


class Open(State):
    @staticmethod
    def open(conn):
        raise RuntimeError("cannot open open connection")

    @staticmethod
    def close(conn):
        print(f"close {conn}")
        conn.set_state(Closed)

    @staticmethod
    def read(conn):
        print(f"read {conn}")

    @staticmethod
    def write(conn, data):
        print(f"write {data} to {conn}")


class Closed(State):
    @staticmethod
    def open(conn):
        print(f"open {conn}")
        conn.set_state(Open)

    @staticmethod
    def close(conn):
        raise RuntimeError("cannon close")

    @staticmethod
    def read(conn):
        raise RuntimeError("cannot read closed connection")

    @staticmethod
    def write(conn, data):
        raise RuntimeError("cannot write closed connection")


def test_connection(capsys):
    c = Connection()
    print(c)
    try:
        c.read()
    except RuntimeError as exc:
        print(exc)
    # c: <class Connection>
    c.open()
    c.read()
    c.write("hello!")
    c.close()
    print(c)
    assert capsys.readouterr().out == textwrap.dedent(
        """\
Connection(Closed)
cannot read closed connection
open Connection(Closed)
read Connection(Open)
write hello! to Connection(Open)
close Connection(Open)
Connection(Closed)
"""
    )


if __name__ == "__main__":
    c = Connection()
    print(c)
    try:
        c.read()
    except RuntimeError as exc:
        print(exc)
    # c: <class Connection>
    c.open()
    c.read()
    c.write("hello!")
    c.close()
    print(c)
