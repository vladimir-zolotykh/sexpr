#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from types import MethodType
from enum import Enum
import pytest
import re
from textwrap import dedent

State = Enum("State", ["OPEN", "CLOSED"])


def open(conn):
    print(f"open {conn}")
    conn.set_state(State.OPEN)


def close(conn):
    print(f"close {conn}")
    conn.set_state(State.CLOSED)


def read(conn):
    print(f"read {conn}")


def write(conn, data):
    print(f"write {data} to {conn}")


class Connection:
    def __init__(self, state=State.CLOSED):
        self.old_state = self.state = None
        self.set_state(state)

    def __repr__(self):
        return f"Connection({self.state})"

    def set_state(self, state):
        if state == self.state:
            return
        self.old_state = self.state
        self.state = state
        self.update_methods()

    def update_methods(self):
        def _error(conn, msg):
            raise RuntimeError(msg)

        if self.state == State.OPEN:
            self.open = MethodType(
                lambda conn: _error(conn, f"already open {conn}"), self
            )
            self.close = MethodType(close, self)
            self.read = MethodType(read, self)
            self.write = MethodType(write, self)
        else:
            self.open = MethodType(open, self)
            self.close = MethodType(
                lambda conn: _error(conn, f"already closed {conn}"), self
            )
            self.read = MethodType(
                lambda conn: _error(conn, f"cannot read {conn}"), self
            )
            self.write = MethodType(
                lambda conn, msg: _error(conn, f"cannot write {conn}"), self
            )


def test_connection_already_open():
    c = Connection()
    c.open()
    with pytest.raises(
        RuntimeError, match=re.escape("already open Connection(State.OPEN)")
    ):
        c.open()


def test_connection_already_closed():
    c = Connection()
    with pytest.raises(
        RuntimeError, match=re.escape("already closed Connection(State.CLOSED)")
    ):
        c.close()


def test_connection_cannot_read():
    c = Connection()
    with pytest.raises(
        RuntimeError, match=re.escape("cannot read Connection(State.CLOSED)")
    ):
        c.read()


def test_connection_cannot_write():
    c = Connection()
    with pytest.raises(
        RuntimeError, match=re.escape("cannot write Connection(State.CLOSED)")
    ):
        c.write("hello")


def main():
    c = Connection()
    print(c.state)
    try:
        c.read()  # TypeError: cannot read closed connection
    except RuntimeError as exc:
        print(exc)
    c.open()
    c.read()
    c.write("hello")  # writing
    c.close()
    print(c.state)


def test_connection_main(capsys):
    main()
    assert capsys.readouterr().out == dedent(
        """\
State.CLOSED
cannot read Connection(State.CLOSED)
open Connection(State.CLOSED)
read Connection(State.OPEN)
write hello to Connection(State.OPEN)
close Connection(State.OPEN)
State.CLOSED
    """
    )


if __name__ == "__main__":
    main()
