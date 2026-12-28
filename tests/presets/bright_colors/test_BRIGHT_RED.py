from simplibs.style.presets.bright_colors import BRIGHT_RED


def test_the_preset_writes_its_sequence() -> None:
    assert BRIGHT_RED.sequence == "\033[91m"


def test_the_preset_styles_a_text() -> None:
    assert BRIGHT_RED("x", use_style=True) == "\033[91mx\033[0m"
    assert BRIGHT_RED("x", use_style=False) == "x"
