from simplibs.style.presets.bright_colors import BRIGHT_WHITE


def test_the_preset_writes_its_sequence() -> None:
    assert BRIGHT_WHITE.sequence == "\033[97m"


def test_the_preset_styles_a_text() -> None:
    assert BRIGHT_WHITE("x", use_style=True) == "\033[97mx\033[0m"
    assert BRIGHT_WHITE("x", use_style=False) == "x"
