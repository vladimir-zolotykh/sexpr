#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
import pytest
import warnings


class BunchMeta(type):
    def __new__(mcls, clsname, bases, clsdict):
        defaults = {}

        def __init__(self, **kwargs):
            for key, val in defaults.items():
                if newval := kwargs.pop(key, None):
                    setattr(self, key, newval)
                else:
                    setattr(self, key, val)
            if kwargs:
                args = ", ".join(f"{a!r}" for a in kwargs)
                warnings.warn(f"{args}: arguments provided, but not used")

        def __repr__(self):
            args = ", ".join(
                f"{k}={v2!r}"
                for k, v in defaults.items()
                if v != (v2 := getattr(self, k))
            )
            return f"{type(self).__name__}({args})"

        newdict = {"__slots__": defaults, "__init__": __init__, "__repr__": __repr__}
        for key, val in clsdict.items():
            if key[:2] == "__" and key[-2:] == "__":
                if key in newdict:
                    raise TypeError(f"{key}: not allowed to override")
                newdict[key] = val
            else:
                defaults[key] = val
        return super().__new__(mcls, clsname, bases, newdict)


class Bunch(metaclass=BunchMeta):
    pass


class Person(Bunch):
    name = "Bob"
    age = 37
    salary = 12000


def test_person_not_allowed_to_override():
    with pytest.raises(TypeError, match="__init__: not allowed to override"):

        class Person(Bunch):
            def __init__(self):
                pass


def test_person():
    bob = Person()
    assert str(bob) == "Person()"
    bob = Person(age=38)
    assert str(bob) == "Person(age=38)"
    max = Person(name="Max", age=40, salary=48000)
    assert str(max) == "Person(name='Max', age=40, salary=48000)"


def test_person_not_used():
    with pytest.raises(
        UserWarning, match="'position': arguments provided, but not used"
    ):
        Person(name="bob", position="Senior Python Developer")


if __name__ == "__main__":
    bob = Person()
    print(bob)
