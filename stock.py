#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from abc import ABC, abstractmethod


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


def Typed(Field):
    def validate(self, val):
        if not isinstance(val, self.expected):
            raise TypeError(f"{val!r} must be of type {self.expected}")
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
            raise ValueError(f"{val!r} must be 0 or above")
        super().validate(val)


class Sized(Field):
    def __init__(self, size=8):
        super().__init__()
        self.size = size

    def validate(self, val):
        if len(val) > self.size:
            raise ValueError(f"{val!r} must have {self.size} char(s) or less")
        super().validate(val)


class SizedString(String, Sized):
    pass


class UnsignedInteger(Integer, Unsigned):
    pass


class UnsignedFloat(Float, Unsigned):
    pass


class Stock:
    name = SizedString("name", size=8)
    shares = UnsignedInteger("shares")
    price = UnsignedFloat("price")

    def __init__(self, name, shares, price):
        self.name = name
        self.shares = shares
        self.price = price


if __name__ == "__main__":
    s = Stock("ACME", 50, 91.1)
    print(s.name, s.shares, s.price)
