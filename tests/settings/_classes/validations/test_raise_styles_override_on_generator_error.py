from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
# Outers
from simplibs.style.settings._classes.validations import raise_styles_override_on_generator_error


def test_raise_styles_override_on_generator_error_contract(subtests) -> None:
    assert_exception_function(
        subtests,
        raise_styles_override_on_generator_error,
        invalid_params=(print,),
        exception_type=ParamError,
        error_name="STYLE_OVERRIDE_ON_GENERATOR",
        label="decorated function",
        expected="A plain function or an `async def` function.",
        problem="A generator runs in steps, so one block cannot cover its body.",
        how_to_fix=(
            "Put a `with` block inside the generator, around the lines that build the text.",
            "Or pass `use_style=True` or `use_style=False` to the style calls.",
        ),
        exception=TypeError,
        verbose=False,
    )
