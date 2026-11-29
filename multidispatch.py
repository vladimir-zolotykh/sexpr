#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from types import MethodType
from inspect import signature, _empty
from functools import wraps
from textwrap import dedent


class MultiDict(dict):
    def __setitem__(self, key, val):
        if key[:2] == "__" and key[-2:] == "__":
            super().__setitem__(key, val)
        else:
            self.setdefault(key, MultiMethod())
            self[key].register(val)


class MultiMethod:
    def __init__(self):
        self.methods = {}

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return MethodType(self, instance)

    def register(self, method):
        sig = signature(method)
        typ = ()
        for k, v in sig.parameters.items():
            if k == "self":
                continue
            if v.annotation is _empty:
                raise TypeError(f"{k} all parameters must be annotated")
            if v.default is not _empty:
                self.methods[typ] = method
            typ = typ + (v.annotation,)
        self.methods[typ] = method

    def __call__(self, *args, **kwargs):
        if kwargs:
            raise TypeError(f"{kwargs} not supported")
        typ = tuple(type(arg) for arg in args[1:])
        return self.methods[typ](*args)


class MultiMeta(type):
    @classmethod
    def __prepare__(mcs, name, bases, /, **kwargs):
        return MultiDict()


class MultiDispatch(metaclass=MultiMeta):
    pass


def show_types(func):
    sig = signature(func)

    @wraps(func)
    def wrapper(self, *args, **kwargs):
        bound = sig.bind(self, *args, **kwargs)
        alist = []
        for k, v in sig.parameters.items():
            if k == "self":
                continue
            if v.default is not _empty and k not in bound.arguments:
                alist.append(f"{v.annotation.__name__}[{v.default}]")
            else:
                alist.append(v.annotation.__name__)
        fname = func.__name__ + "-" + "-".join(alist)
        print(f"{fname}{args}")
        res = func(self, *args, **kwargs)
        return res

    return wrapper


class Box(MultiDispatch):
    @show_types
    def add(self, x: int, y: int) -> int:
        # print(f"add-int-int({x}, {y})")
        return x + y

    @show_types
    def add(self, x: float, y: float = 3.5) -> float:  # noqa: F811
        # print(f"add-float-float({x}, {y})")
        return x + y

    @show_types
    def add(self, x: str, y: str) -> str:  # noqa: F811
        # print(f"add-str-str({x}, {y})")
        return x + y


def test_box_add(capsys):
    b = Box()
    b.add(1, 12)
    b.add(1.0, 12.0)
    b.add(10.0)
    b.add("a", "bc")
    assert capsys.readouterr().out == dedent(
        """\
add-int-int(1, 12)
add-float-float(1.0, 12.0)
add-float-float[3.5](10.0,)
add-str-str('a', 'bc')
"""
    )


if __name__ == "__main__":
    b = Box()
    b.add(1, 12)
    b.add(1.0, 12.0)
    b.add(10.0)
    b.add("a", "bc")
