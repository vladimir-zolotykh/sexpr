#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from operator import itemgetter


class TupleMeta(type):
    def __new__(mcls, clsname, bases, clsdict):
        schema = clsdict.get("schema", [])
        for index, name in enumerate(schema):
            clsdict[name] = property(itemgetter(index))
        return super().__new__(mcls, clsname, bases, clsdict)


class Tuple(tuple, metaclass=TupleMeta):
    def __new__(cls, *args, **kwargs):
        if (n := len(cls.schema)) != len(args):
            raise TypeError(f"{cls} gets {n} arguments")
        return super().__new__(cls, args)


class Exercise(Tuple):
    schema = ["name", "weight", "reps"]


if __name__ == "__main__":
    squat = Exercise("squat", 80.0, 2)
    print(squat.name, squat.weight, squat.reps)
