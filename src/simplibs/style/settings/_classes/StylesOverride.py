from collections.abc import Callable
from contextlib import ContextDecorator
from functools import wraps
from inspect import isasyncgenfunction, iscoroutinefunction, isgeneratorfunction
from typing import Any, TypeVar, cast
# Inners
from .constants import OVERRIDE_TOKENS, STYLES_OVERRIDE
from .validations import (
    raise_styles_override_on_generator_error,
    raise_styles_override_used_as_bool_error,
)


_Function = TypeVar("_Function", bound=Callable[..., Any])


class StylesOverride(ContextDecorator):
    """A `with` block (or a decorator) that overrides the styling answer.

    Created by `styles_disabled()` and `styles_enabled()`. Inside the block
    `get_styles_enabled()` answers with the given value, for the current
    thread or async task only. The previous state is restored when the block
    ends, even after an exception.

    Raises:
        ParamError: If it is used as a yes/no value (`bool(...)`, `if ...:`),
            or as a decorator of a generator or an async generator.
    """

    # ----------------------------------------------------------------------
    # Constructor initialization
    # ----------------------------------------------------------------------
    def __init__(
        self,
        value: bool,
    ) -> None:

        # 1. Remember the answer to give; the manager holds no other state
        self._value = value

    # ----------------------------------------------------------------------
    # Decorator support
    # ----------------------------------------------------------------------
    def __call__(self, func: _Function) -> _Function:
        """Wrap a plain or an `async` function so its whole body is overridden."""

        # 1. A generator body runs in steps, between the caller's own lines — refuse it
        if isgeneratorfunction(func) or isasyncgenfunction(func):
            raise_styles_override_on_generator_error(func)

        # 2. A coroutine runs only when awaited, so the block must surround the await
        if iscoroutinefunction(func):

            @wraps(func)
            async def wrapper(*args: Any, **kwargs: Any) -> Any:
                with self:
                    return await func(*args, **kwargs)

            return cast(_Function, wrapper)

        # 3. A plain function is wrapped by the standard decorator
        return super().__call__(func)

    # ----------------------------------------------------------------------
    # The with-block protocol
    # ----------------------------------------------------------------------
    def __enter__(self) -> None:

        # 1. Set the override and keep the token that undoes it, per context
        token = STYLES_OVERRIDE.set(self._value)
        OVERRIDE_TOKENS.set((*OVERRIDE_TOKENS.get(), token))

    def __exit__(self, *exc_info: object) -> None:

        # 1. Restore the previous state, however the block ended
        *remaining, token = OVERRIDE_TOKENS.get()
        OVERRIDE_TOKENS.set(tuple(remaining))
        STYLES_OVERRIDE.reset(token)

    # ----------------------------------------------------------------------
    # Misuse guard
    # ----------------------------------------------------------------------
    def __bool__(self) -> bool:

        # 1. A block manager is not a yes/no answer — refuse loudly
        raise_styles_override_used_as_bool_error()

    def __repr__(self) -> str:
        return f"StylesOverride({self._value!r})"


_DESIGN_NOTES = """
# StylesOverride — A Block That Refuses to Be a Question

## Purpose
The manager behind `styles_disabled()` and `styles_enabled()`. It sets the
scoped override on entry and restores the previous state on exit.

## Why a Class and Not `@contextmanager`
Any object is true by default, so `if styles_enabled():` would always pass
and quietly do the wrong thing, a name that reads like a question being
an answer to none. `__bool__` makes that mistake fail at once, with a card
that points to `get_styles_enabled()`.

## Usable as a Decorator
A plain function is wrapped by `ContextDecorator`. An `async def` needs its
own wrapper: calling it only creates a coroutine, so a plain wrapper would
leave the block before the body runs, and the override would silently do
nothing. Generators and async generators are refused when decorated: their
body runs in steps between the caller's lines, and keeping the override
inside those steps only is more machinery than the case is worth.

## Tokens Belong to the Context, Not to the Manager
One manager may be shared by several threads or async tasks, and a token can
only be reset in the context that created it. The stack of tokens therefore
lives in `OVERRIDE_TOKENS`, a `ContextVar`, and the manager itself stays
without state. `with` blocks always end in reverse order of their start, so
the latest token is the right one to undo, also for `with m: with m:`.
"""
