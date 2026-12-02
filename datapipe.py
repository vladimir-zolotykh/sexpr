#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from typing import Iterator, TextIO
import os
from pathlib import Path
import re
import gzip
import bz2


def iter_files(top: Path, pat: str) -> Iterator[Path]:
    for dirpath, _, filenames in os.walk(top):
        for name in filenames:
            if re.search(pat, name):
                yield Path(os.path.join(dirpath, name))


def iter_open(files: Iterator[Path]) -> Iterator[TextIO]:
    for file in files:
        if file.endswith(".gz"):
            fd = gzip.open(file, "rb")
        elif file.endswith(".bz2"):
            fd = bz2.open(file, "rb")
        else:
            fd = open(file, "rb")
        with fd:
            yield fd


def iter_joined(files: Iterator[TextIO]) -> Iterator[TextIO]:
    for file in files:
        yield from file


def iter_lines(lines: Iterator[str], pat: str) -> str:
    for line in lines:
        if re.search(pat, line):
            yield line


if __name__ == "__main__":
    for line in iter_lines(
        iter_joined(iter_open(iter_lines("www", pat="0108.bz2"))), pat="200 12382"
    ):
        print(line)
