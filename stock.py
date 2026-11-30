#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from abc import ABC, abstractmethod
import pytest


class Field(ABC):
    def __set_name__(self, owner, name):
        self.name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.name)

    def __set__(self, instance, val):
        self.validate(val)
        setattr(instance, self.name, val)

    @abstractmethod
    def validate(self, val):
        pass


class Typed(Field):
    def validate(self, val):
        if not isinstance(val, self.expected):
            raise TypeError(f"{val!r} must be of type {self.expected!r}")
        super().validate(val)


class String(Typed):
    expected = str


class Float(Typed):
    expected = float


class Integer(Typed):
    expected = int


class Unsigned(Field):
    def validate(self, val):
        if not (val > 0):
            raise ValueError(f"{val!r} must be above 0")
        super().validate(val)


class Sized(Field):
    def __init__(self, size=8):
        super().__init__()
        self.size = size

    def validate(self, val):
        if len(val) > self.size:
            raise ValueError(f"{val!r} must have {self.size} chars or less")
        super().validate(val)


class SizedString(String, Sized):
    pass


class UnsignedInteger(Integer, Unsigned):
    pass


class UnsignedFloat(Float, Unsigned):
    pass


class Stock:
    name = SizedString(size=8)
    shares = UnsignedInteger()
    price = UnsignedFloat()

    def __init__(self, name, shares, price):
        self.name = name
        self.shares = shares
        self.price = price


def test_name():
    class Stock:
        name = SizedString(size=8)

        def __init__(self, name):
            self.name = name

    s = Stock("ACME")
    assert s.name == "ACME"
    with pytest.raises(ValueError, match="'ABRACADABRA' must have 8 chars or less"):
        s.name = "ABRACADABRA"


def test_shares():
    class Stock:
        shares = UnsignedInteger()

        def __init__(self, shares):
            self.shares = shares

    s = Stock(50)
    assert s.shares == 50
    with pytest.raises(TypeError, match="'a lot' must be of type <class 'int'>"):
        s.shares = "a lot"
    with pytest.raises(ValueError, match="-10 must be above 0"):
        s.shares = -10
    with pytest.raises(TypeError, match="10.3 must be of type <class 'int'>"):
        s.shares = 10.3


def test_price():
    class Stock:
        price = UnsignedFloat()

        def __init__(self, price):
            self.price = price

    s = Stock(91.1)
    assert s.price == 91.1
    with pytest.raises(TypeError, match="'too much' must be of type <class 'float'>"):
        s.price = "too much"
    with pytest.raises(ValueError, match="-20.0 must be above 0"):
        s.price = -20.0
    with pytest.raises(TypeError, match="30 must be of type <class 'float'>"):
        s.price = 30


if __name__ == "__main__":
    s = Stock("ACME", 50, 91.1)
    print(s.name, s.shares, s.price)
