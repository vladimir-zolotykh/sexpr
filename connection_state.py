#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK


class Connection:
    def __init__(self):
        self.state = Closed

    def set_state(self, new):
        self.state = new

    def __getattr__(self, name):
        if name in ("open", "close", "read", "write"):
            print(f"{name = }")
            if hasattr(self.state, name):
                return getattr(self.state, name)
            else:
                raise AttributeError(
                    f"{type(self).__name__!r} object has no attribute {name!r}"
                )


class State:
    pass


class Open(State):
    @classmethod
    def open(conn):
        raise RuntimeError("cannot open open connection")

    @classmethod
    def close(conn):
        conn.set_state(Closed)

    @classmethod
    def read(conn):
        print(f"read {conn}")

    @classmethod
    def write(conn, data):
        print(f"write {data} to {conn}")


class Closed(State):
    @classmethod
    def open(conn):
        conn.set_state(Open)

    @classmethod
    def close(conn):
        raise RuntimeError("cannon close")

    @classmethod
    def read(conn):
        raise RuntimeError("cannot read closed connection")

    @classmethod
    def write(conn, data):
        raise RuntimeError("cannot write closed connection")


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
    c.write()
    c.close()
    print(c)
