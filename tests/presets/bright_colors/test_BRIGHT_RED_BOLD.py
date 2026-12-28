from simplibs.style.presets.bright_colors import BRIGHT_RED_BOLD


def test_the_preset_writes_its_sequence() -> None:
    assert BRIGHT_RED_BOLD.sequence == "\033[91;1m"


def test_the_preset_styles_a_text() -> None:
    assert BRIGHT_RED_BOLD("x", use_style=True) == "\033[91;1mx\033[0m"
    assert BRIGHT_RED_BOLD("x", use_style=False) == "x"
