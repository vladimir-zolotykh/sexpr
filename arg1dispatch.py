#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from functools import wraps


def arg1dispatch(func):
    default = func
    registry = {}

    def dispatch(x):
        if x not in registry:
            return default
        func = registry[x]
        return func

    @wraps(func)
    def wrapper(x):
        func = dispatch(x)
        res = func(x)
        return res

    def register(val):
        def decorate(func):
            registry[val] = func
            return func

        return decorate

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
    return x


@qualify.register(3.14)
def _(x):
    print(f"{x} is a float")
    return x


@qualify.register(14)
def _(x):
    print(f"{x} is number 14")
    return x


if __name__ == "__main__":
    qualify(14)
    qualify("hello")
    qualify(3.14)
    qualify(20)
