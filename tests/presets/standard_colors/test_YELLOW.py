from simplibs.style.presets.standard_colors import YELLOW


def test_the_preset_writes_its_sequence() -> None:
    assert YELLOW.sequence == "\033[33m"


def test_the_preset_styles_a_text() -> None:
    assert YELLOW("x", use_style=True) == "\033[33mx\033[0m"
    assert YELLOW("x", use_style=False) == "x"
