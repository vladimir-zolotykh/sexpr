#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from functools import wraps


def arg1dispatch(func):
    registry = {}

    def dispatch(x):
        func = registry[x]
        return func

    def register(val, method):
        registry[val] = method

    @wraps(func)
    def wrapper(x):
        func = dispatch(x)
        res = func(x)
        return res

    wrapper.register = register
    wrapper.registry = registry
    wrapper.dispatch = dispatch
    return wrapper


@arg1dispatch
def qualify(x, *args, **kwargs):
    print(f"{x} unregonized value")


@qualify.register("hello")
def _(x):
    print(f"{x} is string `hello'")


@qualify.register({"a": 1})
def _(x):
    print(f"{x} is a dict")


@qualify.register(14)
def _(x):
    print(f"{x} is number 14")


if __name__ == "__main__":
    qualify(14)
    qualify("hello")
    qualify({"a": 1})
    qualify(20)
