import pytest
import re
from textwrap import dedent
from connection_methodtype import Connection, main


def test_connection_already_open():
    c = Connection()
    c.open()
    with pytest.raises(
        RuntimeError, match=re.escape("already open Connection(State.OPEN)")
    ):
        c.open()


def test_connection_already_closed():
    c = Connection()
    with pytest.raises(
        RuntimeError, match=re.escape("already closed Connection(State.CLOSED)")
    ):
        c.close()


def test_connection_cannot_read():
    c = Connection()
    with pytest.raises(
        RuntimeError, match=re.escape("cannot read Connection(State.CLOSED)")
    ):
        c.read()


def test_connection_cannot_write():
    c = Connection()
    with pytest.raises(
        RuntimeError,
        match=re.escape("cannot write 'hello' to Connection(State.CLOSED)"),
    ):
        c.write("hello")


def test_connection_main(capsys):
    main()
    assert capsys.readouterr().out == dedent(
        """\
State.CLOSED
cannot read Connection(State.CLOSED)
open Connection(State.CLOSED)
read Connection(State.OPEN)
write hello to Connection(State.OPEN)
close Connection(State.OPEN)
State.CLOSED
    """
    )
