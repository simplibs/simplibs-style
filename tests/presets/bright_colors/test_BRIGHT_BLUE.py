from simplibs.style.presets.bright_colors import BRIGHT_BLUE


def test_the_preset_writes_its_sequence() -> None:
    assert BRIGHT_BLUE.sequence == "\033[94m"


def test_the_preset_styles_a_text() -> None:
    assert BRIGHT_BLUE("x", use_style=True) == "\033[94mx\033[0m"
    assert BRIGHT_BLUE("x", use_style=False) == "x"
