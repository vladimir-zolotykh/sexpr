#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from multidispatch import MultiMeta


class State:
    pass


class Open(State):
    pass


class Closed(State):
    pass


class Connection(metaclass=MultiMeta):
    def __init__(self, state: State = Closed()):
        self.state = state

    def set_open(self):
        self.state = Open()

    def set_closed(self):
        self.state = Closed()

    def open(self, state: Open):
        raise TypeError("already open")

    def open(self, state: Closed):  # noqa: F811
        print("opening")
        self.set_open()

    def read(self, state: Open):  # noqa: F811
        print("reading")

    def read(self, state: Closed):  # noqa: F811
        raise TypeError("cannot read closed connection")

    def write(self, state: Open, data: str):  # noqa: F811
        print("writing")

    def write(self, state: Closed, data: str):  # noqa: F811
        raise TypeError("cannot write closed connection")

    def close(self, state: Open):  # noqa: F811
        print("closing")
        self.set_closed()

    def close(self, state: Closed):  # noqa: F811
        raise TypeError("cannot close closed connection")


if __name__ == "__main__":
    c = Connection()
    print(c.state)
    try:
        c.read(c.state)  # TypeError: cannot read closed connection
    except TypeError as exc:
        print(exc)
    c.open(c.state)
    c.read(c.state)
    c.write(c.state, "hello")  # writing
    c.close(c.state)
    print(c.state)
