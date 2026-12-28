from simplibs.style.presets.attributes import UNDERLINE


def test_the_preset_writes_its_sequence() -> None:
    assert UNDERLINE.sequence == "\033[4m"


def test_the_preset_styles_a_text() -> None:
    assert UNDERLINE("x", use_style=True) == "\033[4mx\033[0m"
    assert UNDERLINE("x", use_style=False) == "x"
