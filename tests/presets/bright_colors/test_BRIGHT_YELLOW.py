from simplibs.style.presets.bright_colors import BRIGHT_YELLOW


def test_the_preset_writes_its_sequence() -> None:
    assert BRIGHT_YELLOW.sequence == "\033[93m"


def test_the_preset_styles_a_text() -> None:
    assert BRIGHT_YELLOW("x", use_style=True) == "\033[93mx\033[0m"
    assert BRIGHT_YELLOW("x", use_style=False) == "x"
