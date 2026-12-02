#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from collections import defaultdict
import textwrap


class CachedMeta(type):
    _cached = defaultdict(dict)

    def __call__(cls, *args, **kwargs):
        tup = tuple(args)
        cached = cls._cached
        if cls not in cached or tup not in cached[cls]:
            cached[cls][tup] = super().__call__(*args, **kwargs)
        return cached[cls][tup]


class Cached(metaclass=CachedMeta):
    def __repr__(self):
        args = ", ".join(f"{f}={getattr(self, f)!r}" for f in self._fields)
        return f"{type(self).__name__}({args})"


class Exercise(Cached):
    _fields = ["name", "weight", "reps"]

    def __init__(self, name, weight, reps):
        print(f"Initializing exercise {name}")
        self.name = name
        self.weight = weight
        self.reps = reps


def test_exercise(capsys):
    e = Exercise("squat", 90.0, 2)
    e2 = Exercise("squat", 90.0, 2)
    assert e is e2
    print(e)
    Exercise("squat", 90.5, 2)
    assert capsys.readouterr().out == textwrap.dedent(
        """\
Initializing exercise squat
Exercise(name='squat', weight=90.0, reps=2)
Initializing exercise squat
"""
    )


if __name__ == "__main__":
    e = Exercise("squat", 90.0, 2)
    e2 = Exercise("squat", 90.0, 2)
    assert e is e2
    print(e)
    e3 = Exercise("squat", 90.5, 2)
