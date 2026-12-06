#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from operator import itemgetter
import pytest
import textwrap


class TupleMeta(type):
    def __new__(mcls, clsname, bases, clsdict):
        for k, name in enumerate(clsdict.get("_fields", [])):
            clsdict[name] = property(itemgetter(k))
        return super().__new__(mcls, clsname, bases, clsdict)


class Tuple(tuple, metaclass=TupleMeta):
    def __new__(cls, *args):
        if (n := len(cls._fields)) != len(args):
            raise TypeError(f"{cls.__name__} gets exactly {n} arguments")
        return super().__new__(cls, args)


class Person(Tuple):
    _fields = ["name", "age", "salary"]


def test_person(capsys):
    bob = Person("Bob", 37, 12000)
    print(bob)
    assert capsys.readouterr().out == textwrap.dedent(
        """\
('Bob', 37, 12000)
    """
    )


def test_person_typeerror():
    with pytest.raises(TypeError, match="Person gets exactly 3 arguments"):
        Person("Bob", 37)


if __name__ == "__main__":
    bob = Person("Bob", 37, 12000)
    print(bob)
