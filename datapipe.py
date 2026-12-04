#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from typing import Iterator, TextIO
import os
from pathlib import Path
import re
import gzip
import bz2
from textwrap import dedent
import argparse
import argcomplete


def iter_files(top: Path, pat: str) -> Iterator[Path]:
    for dirpath, _, filenames in os.walk(top):
        for name in filenames:
            if re.search(pat, name):
                yield Path(os.path.join(dirpath, name))


def iter_open(files: Iterator[Path]) -> Iterator[TextIO]:
    for file in files:
        if file.suffix == ".gz":
            fd = gzip.open(file, "rt")
        elif file.suffix == ".bz2":
            fd = bz2.open(file, "rt")
        else:
            fd = open(file, "rt")
        with fd:
            yield fd


def iter_joined(files: Iterator[TextIO]) -> Iterator[str]:
    for file in files:
        yield from file


def iter_lines(lines: Iterator[str], pat: str) -> Iterator[str]:
    for line in lines:
        if re.search(pat, line):
            yield line


def test_108bz2_12382(capsys):
    # one matching line pat="200 12382" in the log file which name ends with "0108.bz2"
    for line in iter_lines(
        iter_joined(iter_open(iter_files(Path("www"), pat="0108.bz2"))), pat="200 12382"
    ):
        print(line, end="")
    assert capsys.readouterr().out == dedent(
        """\
125.25.238.64 - - [24/Feb/2008:01:04:49 -0600] "GET /ply/bookplug.gif HTTP/1.1" 200 12382
"""
    )


def test_newly_made_log(capsys):
    for line in iter_lines(
        iter_joined(iter_open(iter_files(Path("www"), pat="-test"))),
        pat="ieh",
    ):
        print(line, end="")
    assert capsys.readouterr().out == dedent(
        """\
140.180.132.213 - - [24/Feb/2008:00:08:59 -0600] "GET /ieh/ply.html HTTP/1.1" 200 97238
75.54.118.139 - - [24/Feb/2008:00:16:10 -0600] "GET /ieh/index.html HTTP/1.1" 200 8018
125.25.238.64 - - [24/Feb/2008:01:04:47 -0600] "GET /ieh/ HTTP/1.1" 200 8018
124.179.114.61 - - [24/Feb/2008:01:55:57 -0600] "GET /ieh/ HTTP/1.1" 200 8018
122.117.168.219 - - [24/Feb/2008:02:15:15 -0600] "GET /ieh/ply.html HTTP/1.1" 200 97238
"""
    )


parser = argparse.ArgumentParser(
    description="Run print_lines or count_bytes",
    formatter_class=argparse.ArgumentDefaultsHelpFormatter,
)
parser.add_argument("--iter-files-pat", default="0108.bz2")
parser.add_argument("--iter-lines-pat", default="200 12382")
parser.add_argument("--print-lines", action="store_true")
parser.add_argument("--count-bytes", action="store_true")

if __name__ == "__main__":
    argcomplete.autocomplete(parser)
    args = parser.parse_args()
    if not (args.print_lines or args.count_bytes):
        args.print_lines = True
    g: Iterator[str] = iter_lines(
        iter_joined(iter_open(iter_files(Path("www"), pat=args.iter_files_pat))),
        pat=args.iter_lines_pat,
    )
    if args.print_lines:
        for line in g:
            print(line, end="")
    if args.count_bytes:
        print(
            sum((lambda x: 0 if x == "-" else int(x))(s.rsplit(None, 1)[1]) for s in g)
        )
