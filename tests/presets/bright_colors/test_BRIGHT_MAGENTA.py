from simplibs.style.presets.bright_colors import BRIGHT_MAGENTA


def test_the_preset_writes_its_sequence() -> None:
    assert BRIGHT_MAGENTA.sequence == "\033[95m"


def test_the_preset_styles_a_text() -> None:
    assert BRIGHT_MAGENTA("x", use_style=True) == "\033[95mx\033[0m"
    assert BRIGHT_MAGENTA("x", use_style=False) == "x"
