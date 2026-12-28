from contextvars import ContextVar
# Outers
from simplibs.style.settings._classes import StylesOverride
from simplibs.style.settings._classes.constants import OVERRIDE_TOKENS


def test_is_an_empty_context_variable() -> None:
    assert isinstance(OVERRIDE_TOKENS, ContextVar)
    assert OVERRIDE_TOKENS.get() == ()


def test_holds_one_token_per_open_block() -> None:
    with StylesOverride(True):
        with StylesOverride(False):
            assert len(OVERRIDE_TOKENS.get()) == 2

    assert OVERRIDE_TOKENS.get() == ()
