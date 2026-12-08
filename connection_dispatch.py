#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from functools import partial
from textwrap import dedent
from multidispatch import MultiMeta


class State:
    def __repr__(self):
        return type(self).__name__


class Open(State):
    def __repr__(self):
        return type(self).__name__


class Closed(State):
    pass


class _Connection(metaclass=MultiMeta):
    def __init__(self, set_state):
        self.set_state = set_state

    def open(self, state: Open):
        raise TypeError("already open")

    def open(self, state: Closed):  # noqa: F811
        print("opening")
        self.set_state(Open())

    def read(self, state: Open):  # noqa: F811
        print("reading")

    def read(self, state: Closed):  # noqa: F811
        raise TypeError("cannot read closed connection")

    def write(self, state: Open, data: str):  # noqa: F811
        print(f"writing {data!r}")

    def write(self, state: Closed, data: str):  # noqa: F811
        raise TypeError("cannot write closed connection")

    def close(self, state: Open):  # noqa: F811
        print("closing")
        self.set_state(Closed())

    def close(self, state: Closed):  # noqa: F811
        raise TypeError("cannot close closed connection")


class Connection:
    def __init__(self, state: State = Closed()):
        self.state = state
        self._conn = _Connection(self.set_state)

    def set_state(self, new):
        self.state = new

    def __getattr__(self, name):
        if name in ("open", "close", "read", "write"):
            if hasattr(self._conn, name):
                return partial(getattr(self._conn, name), self.state)
            else:
                raise AttributeError(f"{self._conn!r} object has no attribute {name!r}")


def test_connection(capsys):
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
    assert capsys.readouterr().out == dedent(
        """\
Closed
cannot read closed connection
opening
reading
writing 'hello'
closing
Closed
"""
    )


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
