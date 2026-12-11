#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from types import MethodType
from enum import Enum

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
            for func in (close, read, write):
                setattr(self, func.__name__, MethodType(func, self))
        else:
            self.open = MethodType(open, self)
            for name, s in zip(
                ("close", "read"),
                ("already closed", "cannot read"),
            ):
                setattr(
                    self,
                    name,
                    MethodType(lambda conn, m=s: _error(conn, f"{m} {conn}"), self),
                )

            self.write = MethodType(
                lambda conn, data: _error(conn, f"cannot write {data!r} to {conn}"),
                self,
            )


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


if __name__ == "__main__":
    main()
