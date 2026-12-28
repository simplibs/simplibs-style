from contextvars import ContextVar, Token
from typing import Final


OVERRIDE_TOKENS: Final[ContextVar[tuple[Token[bool | None], ...]]] = ContextVar("OVERRIDE_TOKENS", default=())
"""The undo tokens of the override blocks open in the current context, oldest first."""


_DESIGN_NOTES = """
# OVERRIDE_TOKENS — How to Undo the Open Blocks

## Purpose
Each entered override block adds its token here and takes it back on exit.

## Why a Context Variable
A token is valid only in the context that created it. Kept on the manager, the
tokens of two tasks sharing one manager would mix, and `reset` would raise.

## A Tuple, Not a List
A new task starts with a copy of the context, but the copy points to the same
objects. An immutable tuple cannot be changed from the other side.
"""
