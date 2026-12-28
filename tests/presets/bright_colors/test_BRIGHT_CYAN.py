from simplibs.style.presets.bright_colors import BRIGHT_CYAN


def test_the_preset_writes_its_sequence() -> None:
    assert BRIGHT_CYAN.sequence == "\033[96m"


def test_the_preset_styles_a_text() -> None:
    assert BRIGHT_CYAN("x", use_style=True) == "\033[96mx\033[0m"
    assert BRIGHT_CYAN("x", use_style=False) == "x"
