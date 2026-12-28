from collections.abc import Callable
from typing import Any, NoReturn
from simplibs.exception import ParamError


def raise_styles_override_on_generator_error(
    func: Callable[..., Any],
) -> NoReturn:
    """Raise ParamError when a generator is decorated with a styles override.

    Args:
        func: The rejected generator or async generator function.
    """

    # 1. Raise structured ParamError wrapping a TypeError
    raise ParamError(
        error_name="STYLE_OVERRIDE_ON_GENERATOR",
        label="decorated function",
        value=func,
        problem="A generator runs in steps, so one block cannot cover its body.",
        expected="A plain function or an `async def` function.",
        how_to_fix=(
            "Put a `with` block inside the generator, around the lines that build the text.",
            "Or pass `use_style=True` or `use_style=False` to the style calls.",
        ),
        exception=TypeError,
    )


_DESIGN_NOTES = """
# raise_styles_override_on_generator_error — A Block That Would Not Hold

## Purpose
Decorating a generator would end the block before its first line runs. The
mistake would show only as wrongly styled output, so it is refused at once.
"""
